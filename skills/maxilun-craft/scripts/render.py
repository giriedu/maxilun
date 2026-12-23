#!/usr/bin/env python3
"""Render a page to PNG screenshots and probe layout/DOM/reduced-motion integrity.

Single headless Chromium pass used by both maxilun-craft and maxilun-verify:
    python render.py <file-or-url> [--out DIR] [--widths 320,360,768,1440] [--json]
    python render.py <banner.svg> --preset banner [--out DIR] [--json]
    python render.py page.html --greyscale --squint --states "empty=?state=empty,open=click:#menu,dark=js:document.documentElement.dataset.theme='dark'"

Extra checks (PNG names are printed; open and critique each):
  --greyscale  per width, render-<w>-grey.png with grayscale(1): hierarchy must survive without hue.
  --squint     first width, render-<w>-squint.png with blur(6px)+grayscale(1): the Spotlight must still read.
  --states     comma list, one render-state-<name>.png at the first width. Item = name=?query | name=#hash
               (appended to the URL) | name=click:<css selector> (clicked, then shot) | name=js:<expression>.
               A comma inside a selector or expression is not supported; use one item per state.
When --out is omitted a temp folder is used and its path is the first output line (stderr with --json).

Backends, best first:
  1. Playwright (if importable): full-page shots + DOM/overflow/ARIA/console/reduced-motion probe (`probed: true`).
  2. Headless Chrome / Edge / Chromium CLI: first-viewport shots only (`probed: false`, no DOM telemetry).
     Supports --greyscale, --squint and ?query/#hash states (through a filtered iframe frame);
     click:/js: states are skipped with a message, never a crash.
Override the browser binary with MAXILUN_BROWSER. Exit 2 for an unavailable target or renderer.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from http.client import HTTPException
from pathlib import Path
from typing import Any, Dict, List
from urllib.parse import urlparse
from urllib.request import ProxyHandler, build_opener

FOLD_HEIGHT = {320: 720, 360: 760, 390: 844, 768: 1024}
BANNER_PRESETS = {
    "og": (1200, 630),
    "github": (1280, 640),
    "banner": (1280, 420),
    "linkedin": (1584, 396),
    "x": (1500, 500),
    "square": (1080, 1080),
}
MIN_WINDOW = 600


class TargetUnavailable(Exception):
    """A browser error page cannot establish what the requested UI looks like."""


def _check_local_target(url: str) -> None:
    # Chrome CLI can exit 0 and save a network error inside the narrow viewport iframe.
    parsed = urlparse(url)
    if parsed.scheme not in ("http", "https") or parsed.hostname not in ("localhost", "127.0.0.1", "::1"):
        return
    try:
        with build_opener(ProxyHandler({})).open(url, timeout=10) as response:
            if response.status in (204, 205):
                raise TargetUnavailable(f"HTTP {response.status} has no document")
    except (OSError, HTTPException) as exc:
        raise TargetUnavailable(str(exc)) from exc


def _sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def to_url(target: str) -> str:
    if "://" in target:
        return target
    return Path(target).resolve().as_uri()


def _svg_dimensions(svg_path: Path):
    text = svg_path.read_text(encoding="utf-8", errors="ignore")
    m = re.search(
        r'viewBox\s*=\s*["\']\s*[-.\d]+[\s,]+[-.\d]+[\s,]+(\d+(?:\.\d+)?)[\s,]+(\d+(?:\.\d+)?)\s*["\']',
        text,
    )
    if m:
        return int(round(float(m.group(1)))), int(round(float(m.group(2))))
    mw = re.search(r'<svg[^>]*\bwidth\s*=\s*["\']\s*(\d+(?:\.\d+)?)(?:px)?\s*["\']', text, re.I)
    mh = re.search(r'<svg[^>]*\bheight\s*=\s*["\']\s*(\d+(?:\.\d+)?)(?:px)?\s*["\']', text, re.I)
    if mw and mh:
        return int(round(float(mw.group(1)))), int(round(float(mh.group(1))))
    return 1280, 420


def _wrap_svg(svg_path: Path, width: int, height: int, workdir: Path) -> str:
    svg_text = svg_path.read_text(encoding="utf-8", errors="replace")
    wrapper = workdir / f"svg-wrap-{width}x{height}.html"
    wrapper.write_text(
        f'<!doctype html><html><head><meta charset="utf-8">'
        f'<style>html,body{{margin:0;padding:0;width:{width}px;height:{height}px;background:transparent}}'
        f'svg{{display:block;width:100%;height:100%}}</style></head><body>{svg_text}</body></html>',
        encoding="utf-8",
    )
    return wrapper.as_uri()


def find_browser() -> str | None:
    env = os.environ.get("MAXILUN_BROWSER")
    if env and Path(env).exists():
        return env
    for name in ("google-chrome", "chromium", "chromium-browser", "chrome", "msedge", "microsoft-edge"):
        hit = shutil.which(name)
        if hit:
            return hit
    pf = [os.environ.get(k, "") for k in ("PROGRAMFILES", "PROGRAMFILES(X86)", "LOCALAPPDATA")]
    candidates = [Path(p) / rel for p in pf if p for rel in (
        "Google/Chrome/Application/chrome.exe", "Microsoft/Edge/Application/msedge.exe", "Chromium/Application/chrome.exe")]
    candidates += [Path("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"),
                   Path("/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge"),
                   Path("/Applications/Chromium.app/Contents/MacOS/Chromium")]
    return next((str(c) for c in candidates if c.exists()), None)


GREY_CSS = "grayscale(1)"
SQUINT_CSS = "blur(6px) grayscale(1)"


def parse_states(spec: str | None) -> List[Dict[str, str]]:
    """'a=?x=1,b=#top,c=click:#btn,d=js:expr' -> [{name, kind, value}]. Raises ValueError on a malformed item."""
    states: List[Dict[str, str]] = []
    for item in [i for i in (spec or "").split(",") if i.strip()]:
        name, sep, val = item.partition("=")
        name, val = name.strip(), val.strip()
        if not sep or not re.fullmatch(r"[\w-]+", name) or not val:
            raise ValueError(f"bad --states item {item!r}; expected name=?query | name=#hash | name=click:SEL | name=js:EXPR")
        if val.startswith(("?", "#")):
            states.append({"name": name, "kind": "url", "value": val})
        elif val.startswith("click:"):
            states.append({"name": name, "kind": "click", "value": val[6:].strip()})
        elif val.startswith("js:"):
            states.append({"name": name, "kind": "js", "value": val[3:].strip()})
        else:
            raise ValueError(f"bad --states item {item!r}; value must start with ?, #, click: or js:")
    return states


def state_url(url: str, value: str) -> str:
    base, _, frag = url.partition("#")
    if value.startswith("#"):
        return base + value
    if "?" in base:
        return base + "&" + value[1:] + ("#" + frag if frag else "")
    return base + value + ("#" + frag if frag else "")


def _viewport_height(width: int, height: int | None, is_svg: bool, is_preset: bool) -> int:
    if is_svg or is_preset:
        return height or 420
    if height is not None:
        return height
    return FOLD_HEIGHT.get(width, 900)


def with_playwright(
    url: str, widths: List[int], height: int | None, out: Path,
    is_svg: bool = False, is_preset: bool = False, quiet: bool = False,
    greyscale: bool = False, squint: bool = False, states: List[Dict[str, str]] | None = None,
) -> Dict[str, Any] | None:
    try:
        from playwright.sync_api import Error, sync_playwright
    except ImportError:
        return None

    results: List[Dict[str, Any]] = []
    console_errors: List[str] = []
    page_errors: List[str] = []
    a11y_summary: Dict[str, Any] = {}
    reduced_motion_summary: Dict[str, Any] = {}
    extras: List[Dict[str, Any]] = []
    full = not (is_svg or is_preset)

    def navigate(page, target: str) -> None:
        try:
            response = page.goto(target, wait_until="networkidle")
        except Error as exc:
            raise TargetUnavailable(str(exc).splitlines()[0]) from exc
        if response is not None and (response.status >= 400 or response.status in (204, 205)):
            raise TargetUnavailable(f"HTTP {response.status}")

    def filtered_shot(page, css: str, png: Path) -> None:
        page.evaluate("f => { document.documentElement.style.setProperty('filter', f, 'important'); }", css)
        page.screenshot(path=str(png), full_page=full)
        page.evaluate("() => document.documentElement.style.removeProperty('filter')")

    with sync_playwright() as p:
        channel = os.environ.get("MAXILUN_BROWSER_CHANNEL") or None
        fallback = find_browser() if not channel and not Path(p.chromium.executable_path).exists() else None
        browser = p.chromium.launch(channel=channel, executable_path=fallback)
        for idx, w in enumerate(widths):
            h = _viewport_height(w, height, is_svg, is_preset)
            local = os.environ.get("MAXILUN_LOCAL_PROBE") == "1"
            page = browser.new_page(viewport={"width": w, "height": h}, service_workers="block" if local else "allow")
            if local:
                # The harness uses isolated, read-only fixtures. Standalone render keeps its normal network behavior.
                def local_request(route):
                    request = route.request
                    dest = urlparse(request.url)
                    origin = urlparse(url)
                    if request.method not in ("GET", "HEAD") or (dest.scheme, dest.netloc) != (origin.scheme, origin.netloc):
                        route.abort()
                    elif dest.scheme == "file" and dest.path.startswith(origin.path.rsplit("/", 1)[0] + "/"):
                        route.continue_()
                    elif dest.scheme in ("http", "https"):
                        response = route.fetch(max_redirects=0, timeout=10000)
                        if 300 <= response.status < 400:
                            route.abort()
                        else:
                            route.fulfill(response=response)
                    else:
                        route.abort()
                page.route("**/*", local_request)
                page.route_web_socket("**/*", lambda ws: ws.close())
            vp_page_errors: List[str] = []
            vp_console_errors: List[str] = []
            page.on("pageerror", lambda err, store=vp_page_errors: store.append(str(err)))
            page.on("console", lambda msg, store=vp_console_errors: store.append(msg.text) if msg.type == "error" else None)

            navigate(page, url)
            png = out.resolve() / f"render-{w}.png"
            page.screenshot(path=str(png), full_page=not (is_svg or is_preset))
            metrics = page.evaluate("""() => {
                const ph = document.documentElement.style.overflowX;
                const pb = document.body ? document.body.style.overflowX : '';
                document.documentElement.style.setProperty('overflow-x', 'visible', 'important');
                if (document.body) document.body.style.setProperty('overflow-x', 'visible', 'important');
                const sw = document.documentElement.scrollWidth;
                const cw = document.documentElement.clientWidth;
                document.documentElement.style.overflowX = ph;
                if (document.body) document.body.style.overflowX = pb;
                const emptyBody = !document.body || (
                    document.body.innerText.trim().length === 0 &&
                    document.querySelectorAll('svg, canvas, img').length === 0
                );
                const buttons = [...document.querySelectorAll('button:enabled')].filter(el =>
                    (el.type === 'button' || !el.form) && el.getClientRects().length &&
                    !el.closest('a[href]') && !el.matches('[aria-disabled=true]'));
                const passwordToggle = buttons.some(el => el.hasAttribute('data-toggle-pw') ||
                    (el.hasAttribute('aria-pressed') && el.parentElement.querySelector('input[type=password]')));
                const layout = [...document.querySelectorAll('header,nav,main,h1,h2,section,form,aside,button,img,canvas,video')]
                    .filter(el => el.getClientRects().length && el.getBoundingClientRect().top < innerHeight)
                    .slice(0, 16).map(el => {
                        const {x, y, width, height} = el.getBoundingClientRect();
                        return [el.localName, ...[x,y,width,height].map(Math.round)];
                    });
                return {scrollW: sw, clientW: cw, emptyBody, hasButton: buttons.length > 0, passwordToggle, layout};
            }""")
            overflow = metrics["scrollW"] - metrics["clientW"]

            if greyscale:
                gpng = out.resolve() / f"render-{w}-grey.png"
                filtered_shot(page, GREY_CSS, gpng)
                extras.append({"kind": "greyscale", "w": w, "png": str(gpng)})
                if not quiet:
                    print(f"{gpng}  (greyscale {w}px)")
            if squint and idx == 0:
                spng = out.resolve() / f"render-{w}-squint.png"
                filtered_shot(page, SQUINT_CSS, spng)
                extras.append({"kind": "squint", "w": w, "png": str(spng)})
                if not quiet:
                    print(f"{spng}  (squint {w}px: blur 6px + grey)")

            svg_metrics = {"clashes": 0, "clipped": 0}
            dom_metrics = {"header_clashes": 0, "text_overflow_clip": 0, "sticky_occlusion": 0, "glued_text_siblings": 0, "fold_toolbar_bloat": 0}
            if is_svg:
                svg_metrics = page.evaluate("""() => {
                    const svg = document.querySelector('svg');
                    const sr = svg ? svg.getBoundingClientRect() : {left: 0, top: 0, right: window.innerWidth, bottom: window.innerHeight};
                    const boxes = [...document.querySelectorAll('svg text')].map(el => ({
                        t: (el.textContent || '').trim().slice(0, 24), r: el.getBoundingClientRect()
                    })).filter(b => b.t && b.r.width > 0 && b.r.height > 0);
                    const hit = (a, b) => a.left < b.right && b.left < a.right && a.top < b.bottom && b.top < a.bottom;
                    let clashes = 0, clipped = 0;
                    for (let i = 0; i < boxes.length; i++) {
                        const r = boxes[i].r;
                        if (r.left < sr.left - 1 || r.right > sr.right + 1 || r.top < sr.top - 1 || r.bottom > sr.bottom + 1)
                            clipped++;
                        for (let j = i + 1; j < boxes.length; j++)
                            if (hit(r, boxes[j].r)) clashes++;
                    }
                    return {clashes, clipped};
                }""")
            else:
                dom_metrics = page.evaluate("""() => {
                    const isVis = (el) => {
                        const cs = getComputedStyle(el);
                        if (cs.display === 'none' || cs.visibility === 'hidden' || parseFloat(cs.opacity || '1') === 0) return false;
                        const r = el.getBoundingClientRect();
                        return r.width > 1 && r.height > 1;
                    };
                    // 1. Header/top-nav sibling overlap (e.g. nav link colliding with notification icon)
                    let header_clashes = 0;
                    const bars = [...document.querySelectorAll('header, nav')].filter(b => {
                        if (!isVis(b)) return false;
                        const r = b.getBoundingClientRect();
                        return r.top < 120 && r.height <= 140 && r.width > 240;
                    });
                    for (const bar of bars) {
                        const items = [...bar.querySelectorAll('a, button, [role="button"]')].filter(isVis);
                        for (let i = 0; i < items.length; i++) {
                            for (let j = i + 1; j < items.length; j++) {
                                if (items[i].contains(items[j]) || items[j].contains(items[i])) continue;
                                const a = items[i].getBoundingClientRect();
                                const b = items[j].getBoundingClientRect();
                                const ox = Math.min(a.right, b.right) - Math.max(a.left, b.left);
                                const oy = Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top);
                                if (ox > 2 && oy > 2) header_clashes++;
                            }
                        }
                    }
                    // 2. Controls/badges whose text spills outside their own border box
                    let text_overflow_clip = 0;
                    const ctrlEls = [...document.querySelectorAll('header a, header button, nav a, nav button, header span, nav span, button')].filter(isVis);
                    for (const el of ctrlEls) {
                        if (el.scrollWidth > el.clientWidth + 3 && el.clientWidth > 0) {
                            const cs = getComputedStyle(el);
                            if (cs.overflowX !== 'auto' && cs.overflowX !== 'scroll') {
                                text_overflow_clip++;
                            }
                        }
                    }
                    // 3. Sticky/fixed top header overlapping main content controls/headings below it
                    let sticky_occlusion = 0;
                    const stickyBar = [...document.querySelectorAll('header, nav')].find(el => {
                        if (!isVis(el)) return false;
                        const cs = getComputedStyle(el);
                        const r = el.getBoundingClientRect();
                        return (cs.position === 'sticky' || cs.position === 'fixed') && r.top <= 4 && r.height >= 32 && r.width >= window.innerWidth * 0.5;
                    });
                    if (stickyBar) {
                        const hr = stickyBar.getBoundingClientRect();
                        const targets = [...document.querySelectorAll('main h1, main h2, main label, main input, main select, main button')].filter(el => !stickyBar.contains(el) && isVis(el));
                        for (const el of targets.slice(0, 16)) {
                            const r = el.getBoundingClientRect();
                            if (r.top < hr.bottom - 2 && r.bottom > hr.top + 2) {
                                sticky_occlusion++;
                            }
                        }
                    }
                    // 4. Heading + adjacent sibling badge/counter glued on the same row with < 4px gap
                    let glued_text_siblings = 0;
                    const scopeRoot = document.querySelector('main') || document.body;
                    if (scopeRoot) {
                        const headings = [...scopeRoot.querySelectorAll('h1, h2, h3, h4')].filter(isVis);
                        for (const h of headings) {
                            const sib = h.nextElementSibling;
                            if (!sib || !isVis(sib)) continue;
                            const ht = (h.innerText || h.textContent || '').trim();
                            const st = (sib.innerText || sib.textContent || '').trim();
                            if (ht.length < 3 || st.length < 2) continue;
                            const a = h.getBoundingClientRect();
                            const b = sib.getBoundingClientRect();
                            const sameRow = Math.abs(a.top - b.top) < Math.max(a.height, b.height) * 0.7;
                            const gapX = b.left - a.right;
                            if (sameRow && b.left >= a.left && gapX < 4) {
                                glued_text_siblings++;
                            }
                        }
                    }
                    // 5. Bloated multi-row dashboard filter toolbar (>115px tall on desktop >=1024px) pushing data off the 720px fold
                    let fold_toolbar_bloat = 0;
                    if (scopeRoot && window.innerWidth >= 1024) {
                        const candidates = [...scopeRoot.querySelectorAll('div, section, form')].filter(el => {
                            if (!isVis(el)) return false;
                            if (el.querySelector('input[type="password"], textarea')) return false;
                            const selects = el.querySelectorAll('select');
                            const inputs = el.querySelectorAll('input:not([type="hidden"])');
                            if (selects.length < 2 && !(selects.length >= 1 && inputs.length >= 1)) return false;
                            if (el.querySelector('table, canvas, h1')) return false;
                            const r = el.getBoundingClientRect();
                            return r.top < 460 && r.height > 115 && r.height < 360;
                        });
                        // Keep innermost bloated filter wrapper(s) so nested divs don't double-count
                        const leafBloated = candidates.filter(el => !candidates.some(other => other !== el && el.contains(other)));
                        fold_toolbar_bloat = leafBloated.length;
                    }
                    return {header_clashes, text_overflow_clip, sticky_occlusion, glued_text_siblings, fold_toolbar_bloat};
                }""")

            if idx == len(widths) - 1:
                a11y_summary = page.evaluate("""() => {
                    const interactive = [...document.querySelectorAll('button, a[href]')];
                    const unnamed = interactive.filter(el => {
                        const txt = (el.innerText || el.textContent || '').trim();
                        const aria = (el.getAttribute('aria-label') || el.getAttribute('title') || '').trim();
                        return !txt && !aria;
                    }).length;
                    const imgsMissingAlt = [...document.querySelectorAll('img')].filter(img => !img.hasAttribute('alt')).length;
                    return {interactive_count: interactive.length, unnamed_controls: unnamed, imgs_missing_alt: imgsMissingAlt};
                }""")
                page.emulate_media(reduced_motion="reduce")
                reduced_motion_summary = page.evaluate("""() => {
                    const body = document.body;
                    if (!body) return {visible: false, active_long_transitions: 0};
                    const st = getComputedStyle(body);
                    let longDur = 0;
                    for (const el of document.querySelectorAll('*')) {
                        const cs = getComputedStyle(el);
                        const durs = (cs.animationDuration + ',' + cs.transitionDuration).split(',');
                        for (const raw of durs) {
                            const val = parseFloat(raw);
                            const ms = raw.includes('ms') ? val : val * 1000;
                            if (!Number.isNaN(ms) && ms > 80 && (cs.animationName !== 'none' || cs.transitionProperty !== 'all')) {
                                longDur++;
                                break;
                            }
                        }
                    }
                    return {visible: st.visibility !== 'hidden' && parseFloat(st.opacity || '1') > 0, active_long_transitions: longDur};
                }""")

            console_errors.extend(vp_console_errors)
            page_errors.extend(vp_page_errors)
            passed = (
                overflow <= 0
                and not vp_page_errors
                and not vp_console_errors
                and not metrics["emptyBody"]
                and svg_metrics["clashes"] == 0
                and svg_metrics["clipped"] == 0
                and dom_metrics["header_clashes"] == 0
                and dom_metrics["text_overflow_clip"] == 0
                and dom_metrics["sticky_occlusion"] == 0
                and dom_metrics["glued_text_siblings"] == 0
                and dom_metrics["fold_toolbar_bloat"] == 0
            )
            results.append({
                "w": w,
                "h": h,
                "png": str(png),
                "png_sha256": _sha256_file(png),
                "scrollW": metrics["scrollW"],
                "clientW": metrics["clientW"],
                "overflow": overflow,
                "empty_body": metrics["emptyBody"],
                "has_button": metrics["hasButton"],
                "password_toggle": metrics["passwordToggle"],
                "layout": metrics["layout"],
                "svg_text_clashes": svg_metrics["clashes"],
                "svg_text_clipped": svg_metrics["clipped"],
                "header_clashes": dom_metrics["header_clashes"],
                "text_overflow_clip": dom_metrics["text_overflow_clip"],
                "sticky_occlusion": dom_metrics["sticky_occlusion"],
                "glued_text_siblings": dom_metrics["glued_text_siblings"],
                "fold_toolbar_bloat": dom_metrics["fold_toolbar_bloat"],
                "page_errors": len(vp_page_errors),
                "console_errors": len(vp_console_errors),
                "passed": passed,
            })
            if not quiet:
                note = f"  HORIZONTAL OVERFLOW {overflow}px" if overflow > 0 else "  no horizontal overflow"
                if is_svg:
                    note += f"  svg_text_clashes={svg_metrics['clashes']} svg_text_clipped={svg_metrics['clipped']}"
                elif any(dom_metrics.values()):
                    note += (
                        f"  DOM_COLLISIONS(header_clashes={dom_metrics['header_clashes']},"
                        f" text_overflow_clip={dom_metrics['text_overflow_clip']},"
                        f" sticky_occlusion={dom_metrics['sticky_occlusion']},"
                        f" glued_text_siblings={dom_metrics['glued_text_siblings']},"
                        f" fold_toolbar_bloat={dom_metrics['fold_toolbar_bloat']})"
                    )
                print(f"{png}  ({w}x{h}){note}")
            page.close()
        for st in states or []:
            w = widths[0]
            page = browser.new_page(viewport={"width": w, "height": _viewport_height(w, height, is_svg, is_preset)})
            spng = out.resolve() / f"render-state-{st['name']}.png"
            try:
                navigate(page, state_url(url, st["value"]) if st["kind"] == "url" else url)
                if st["kind"] == "click":
                    page.click(st["value"], timeout=5000)
                    page.wait_for_timeout(300)
                elif st["kind"] == "js":
                    page.evaluate(st["value"])
                    page.wait_for_timeout(300)
                page.screenshot(path=str(spng), full_page=full)
                extras.append({"kind": "state", "name": st["name"], "w": w, "png": str(spng)})
                if not quiet:
                    print(f"{spng}  (state {st['name']} @ {w}px)")
            except Exception as exc:  # one broken state must not hide the others
                msg = str(exc).strip().splitlines()[0] if str(exc).strip() else type(exc).__name__
                extras.append({"kind": "state", "name": st["name"], "w": w, "png": None, "error": msg})
                print(f"state {st['name']} FAILED: {msg}", file=sys.stderr)
            page.close()
        browser.close()

    return {
        "extras": extras,
        "probed": True,
        "backend": "Playwright Chromium",
        "viewports": results,
        "console_errors": console_errors,
        "page_errors": page_errors,
        "a11y": a11y_summary,
        "reduced_motion": reduced_motion_summary,
    }


def with_cli(
    url: str, widths: List[int], height: int | None, out: Path,
    is_svg: bool = False, is_preset: bool = False, quiet: bool = False,
    greyscale: bool = False, squint: bool = False, states: List[Dict[str, str]] | None = None,
) -> Dict[str, Any] | None:
    exe = find_browser()
    if not exe:
        return None
    _check_local_target(url)
    profile = tempfile.mkdtemp(prefix="maxilun-render-")
    results: List[Dict[str, Any]] = []
    extras: List[Dict[str, Any]] = []

    def shoot(png: Path, shot_url: str, win_w: int, h: int) -> bool:
        fresh = Path(profile) / png.name
        fresh.unlink(missing_ok=True)
        proc = subprocess.run([exe, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--no-first-run",
                        "--allow-file-access-from-files", f"--user-data-dir={profile}", "--virtual-time-budget=4000",
                        f"--window-size={win_w},{h}", f"--screenshot={fresh}", shot_url],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=90, check=False)
        if proc.returncode or not fresh.is_file() or not fresh.stat().st_size:
            return False
        shutil.move(str(fresh), png)
        return True

    def filtered(png: Path, target_url: str, w: int, h: int, css: str) -> bool:
        frame = Path(profile) / f"filter-{png.stem}.html"
        frame.write_text(f'<!doctype html><body style="margin:0;background:#fff">'
                         f'<iframe src="{target_url}" style="display:block;width:{w}px;height:{h}px;border:0;filter:{css}">'
                         f'</iframe></body>', encoding="utf-8")
        return shoot(png, frame.as_uri(), max(w, MIN_WINDOW), h)

    try:
        for w in widths:
            h = _viewport_height(w, height, is_svg, is_preset)
            png = out.resolve() / f"render-{w}.png"
            shot_url, win_w, note = url, w, ""
            if w < MIN_WINDOW:
                frame = Path(profile) / f"frame-{w}.html"
                frame.write_text(f'<!doctype html><body style="margin:0;background:#6b6b6b">'
                                 f'<iframe src="{url}" style="display:block;width:{w}px;height:{h}px;border:0;background:#fff">'
                                 f'</iframe></body>', encoding="utf-8")
                shot_url, win_w, note = frame.as_uri(), MIN_WINDOW, f"; page is the left {w}px, grey is outside it"
            if not shoot(png, shot_url, win_w, h):
                print(f"could not render {w}px with {exe}", file=sys.stderr)
                return None
            results.append({
                "w": w,
                "h": h,
                "png": str(png),
                "png_sha256": _sha256_file(png),
                "probed": False,
            })
            if not quiet:
                print(f"{png}  ({w}x{h}, first viewport only; overflow not probed{note})")
            if greyscale:
                gpng = out.resolve() / f"render-{w}-grey.png"
                if filtered(gpng, url, w, h, GREY_CSS):
                    extras.append({"kind": "greyscale", "w": w, "png": str(gpng)})
                    if not quiet:
                        print(f"{gpng}  (greyscale {w}px, first viewport)")
            if squint and w == widths[0]:
                spng = out.resolve() / f"render-{w}-squint.png"
                if filtered(spng, url, w, h, SQUINT_CSS):
                    extras.append({"kind": "squint", "w": w, "png": str(spng)})
                    if not quiet:
                        print(f"{spng}  (squint {w}px: blur 6px + grey, first viewport)")
        for st in states or []:
            w = widths[0]
            h = _viewport_height(w, height, is_svg, is_preset)
            if st["kind"] != "url":
                msg = f"--states {st['name']}={st['kind']}: needs Playwright (skipped on the headless-CLI fallback)"
                extras.append({"kind": "state", "name": st["name"], "w": w, "png": None, "error": msg})
                print(msg, file=sys.stderr)
                continue
            spng = out.resolve() / f"render-state-{st['name']}.png"
            target = state_url(url, st["value"])
            try:
                _check_local_target(target)
            except TargetUnavailable as exc:
                extras.append({"kind": "state", "name": st["name"], "w": w, "png": None, "error": str(exc)})
                print(f"state {st['name']} FAILED: {exc}", file=sys.stderr)
                continue
            if filtered(spng, target, w, h, "none"):
                extras.append({"kind": "state", "name": st["name"], "w": w, "png": str(spng)})
                if not quiet:
                    print(f"{spng}  (state {st['name']} @ {w}px, first viewport)")
            else:
                extras.append({"kind": "state", "name": st["name"], "w": w, "png": None, "error": "render failed"})
                print(f"state {st['name']} FAILED to render", file=sys.stderr)
    finally:
        shutil.rmtree(profile, ignore_errors=True)
    return {
        "extras": extras,
        "probed": False,
        "backend": f"Headless Browser CLI ({Path(exe).name}); DOM/overflow not probed",
        "viewports": results,
        "console_errors": [],
        "page_errors": [],
        "a11y": {},
        "reduced_motion": {},
    }


def main(argv: List[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("target", help="HTML/SVG file path or http(s) URL (serve SPAs and dev builds over HTTP)")
    ap.add_argument("--out", default=None, help="output folder (default: a temp folder)")
    ap.add_argument("--widths", default="320,360,768,1440")
    ap.add_argument("--height", type=int, default=None, help="explicit viewport height (overrides per-width fold heights)")
    ap.add_argument("--preset", choices=sorted(BANNER_PRESETS), default=None,
                    help="fixed banner/OG canvas size (og=1200x630, github=1280x640, banner=1280x420, linkedin=1584x396, x=1500x500, square=1080x1080)")
    ap.add_argument("--greyscale", action="store_true", help="extra render-<w>-grey.png per width (grayscale filter)")
    ap.add_argument("--squint", action="store_true", help="extra render-<w0>-squint.png (blur 6px + grayscale) at the first width")
    ap.add_argument("--states", default=None,
                    help="comma list of name=?query | name=#hash | name=click:<css> | name=js:<expr>; one PNG per state at the first width")
    ap.add_argument("--json", action="store_true", help="output machine-readable probe telemetry JSON")
    a = ap.parse_args(argv)

    try:
        states = parse_states(a.states)
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 2
    out = Path(a.out or tempfile.mkdtemp(prefix="maxilun-shots-")).resolve()
    out.mkdir(parents=True, exist_ok=True)
    if not a.out:
        print(f"output folder: {out}", file=sys.stderr if a.json else sys.stdout)
    is_url = "://" in a.target
    is_svg = Path(urlparse(a.target).path if is_url else a.target).suffix.lower() == ".svg"
    source_hash = _sha256_file(Path(a.target).resolve()) if (not is_url and Path(a.target).is_file()) else None

    err_msg = ("[UNVERIFIED] no renderer: install Playwright (pip install playwright && playwright install chromium) "
               "or Chrome/Edge, or set MAXILUN_BROWSER.")
    tmp_wrap = None
    try:
        if a.preset:
            pw, ph = BANNER_PRESETS[a.preset]
            widths, height = [pw], ph
        elif is_svg:
            if not is_url and Path(a.target).is_file():
                sw, sh = _svg_dimensions(Path(a.target))
                widths, height = [sw], sh
            else:
                widths, height = [1280], 420
        else:
            widths = [int(w) for w in a.widths.split(",") if w.strip()]
            height = a.height

        if is_svg and not is_url:
            tmp_wrap = Path(tempfile.mkdtemp(prefix="maxilun-svgwrap-"))
            url = _wrap_svg(Path(a.target).resolve(), widths[0], height or 420, tmp_wrap)
        else:
            url = to_url(a.target)

        report = with_playwright(url, widths, height, out, is_svg=is_svg, is_preset=bool(a.preset), quiet=a.json,
                                greyscale=a.greyscale, squint=a.squint, states=states)
        if report is None and os.environ.get("MAXILUN_LOCAL_PROBE") != "1":
            report = with_cli(url, widths, height, out, is_svg=is_svg, is_preset=bool(a.preset), quiet=a.json,
                              greyscale=a.greyscale, squint=a.squint, states=states)
        if report is not None:
            report["target"] = a.target
            report["out"] = str(out)
            report["source_sha256"] = source_hash
            if a.json:
                print(json.dumps(report, indent=2))
            else:
                print("Now open every PNG above and critique what you see (see maxilun-craft SKILL.md §7).")
            return 0
    except TargetUnavailable as exc:
        err_msg = f"[UNVERIFIED] target unavailable: {exc}"
    finally:
        if tmp_wrap:
            shutil.rmtree(tmp_wrap, ignore_errors=True)

    if a.json:
        print(json.dumps({"target": a.target, "source_sha256": source_hash, "probed": False,
                          "backend": None, "error": err_msg, "viewports": []}, indent=2))
    else:
        print(err_msg, file=sys.stderr)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
