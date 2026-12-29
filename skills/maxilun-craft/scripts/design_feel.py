#!/usr/bin/env python3
"""design_feel - presses the controls of a rendered page and reports the ones that do not answer.

Used by design_engine.py feel and gate. It looks for:
  dead-control        a click changes nothing: no element, address, focus, scroll position, or dialog
  no-press            nothing changes under the finger while it is down
  no-focus            keyboard focus cannot be seen
  mouse-only          something that looks clickable or draggable and cannot be reached with a keyboard
  loops-when-calm     an endless animation keeps running under prefers-reduced-motion
  restless            more than three endless animations at once

Clicks are only sent to local pages (a file or localhost), each on a fresh copy, with every request that could
change data blocked. On any other address controls are pressed and released outside, never activated.
A press proves that something answers. Whether the answer is the right one takes a person.
"""
from __future__ import annotations

from urllib.parse import urlparse

LIMIT = 24
CLICKS = 12  # each click needs a fresh page; twelve kinds of control cover a screen

HELPERS = r"""() => {
  const css = ['transform','scale','translate','backgroundColor','backgroundImage','boxShadow','opacity','filter','borderTopColor','borderBottomWidth','color','outlineStyle','outlineWidth','outlineColor','textDecorationLine','stroke','fill'];
  const shown = (el) => { const r = el.getBoundingClientRect(); return r.width > 4 && r.height > 4 && el.checkVisibility({ opacityProperty: true, visibilityProperty: true }) && !el.closest('[inert],[aria-hidden=true]'); };
  const face = (el) => [el, ...el.querySelectorAll('*')].slice(0, 40).map((e) => [null, '::before', '::after'].map((p) => { const c = getComputedStyle(e, p); return css.map((k) => c[k]).join(); }).join('|')).join('/');
  const name = (el) => (el.id ? '#' + el.id : el.localName + (el.classList[0] ? '.' + el.classList[0] : '')) + ' "' + (el.getAttribute('aria-label') || el.innerText || el.value || '').trim().replace(/\s+/g, ' ').slice(0, 32) + '"';
  const controls = () => [...document.querySelectorAll('button, a[href], [role=button], [role=tab], [role=switch], [role=menuitem], summary')]
    .filter((el) => shown(el) && !el.disabled && el.getAttribute('aria-disabled') !== 'true');
  window.__feel = { shown, face, name, controls };
}"""

LIST = r"""() => { const seen = {}; return window.__feel.controls().map((el, i) => {
  // Ten rows with the same button are one design decision: press two of them.
  const kind = el.localName + '.' + [...el.classList].sort().join('.') + (el.classList.length ? '' : el.closest('[class]')?.className || el.id);
  seen[kind] = (seen[kind] || 0) + 1;
  return { i, name: window.__feel.name(el), use: seen[kind] <= 2, link: el.localName === 'a' ? el.getAttribute('href') : null };
}).filter((c) => c.use); }"""

MOUSE_ONLY = r"""() => {
  const reach = 'a[href],button,input,select,textarea,summary,label,[tabindex]:not([tabindex="-1"]),[contenteditable=true]';
  return [...document.body.querySelectorAll('*')].filter((el) => /^(pointer|grab|move)$/.test(getComputedStyle(el).cursor)
    && getComputedStyle(el.parentElement).cursor !== getComputedStyle(el).cursor && window.__feel.shown(el)
    && !el.closest(reach) && !el.querySelector(reach)).slice(0, 6).map(window.__feel.name);
}"""

LOOPS = r"""() => document.getAnimations().filter((a) => a.playState === 'running' && a.effect?.getComputedTiming().iterations === Infinity
  && a.effect.target && window.__feel.shown(a.effect.target)).map((a) => window.__feel.name(a.effect.target))"""

WATCH = r"""() => {
  const w = window.__feelWatch = { seen: new Set(), quiet: new Set(), on: false }, ids = new WeakMap(); let n = 0;
  const id = (t) => { if (!ids.has(t)) ids.set(t, ++n); return ids.get(t); };
  new MutationObserver((list) => { for (const m of list) (w.on ? w.seen : w.quiet).add(id(m.target) + m.type + (m.attributeName || '')); })
    .observe(document, { subtree: true, childList: true, attributes: true, characterData: true });
  w.state = () => [location.href, Math.round(scrollX), Math.round(scrollY), document.querySelectorAll('dialog[open],:popover-open,details[open]').length,
    [...document.querySelectorAll('*')].reduce((s, e) => s + e.scrollLeft + e.scrollTop, 0) | 0].join();
}"""


def is_local(url: str) -> bool:
    parts = urlparse(url)
    return parts.scheme == "file" or (parts.hostname or "") in ("localhost", "127.0.0.1", "::1")


def finding(rule, level, at, message, fix):
    return {"rule": rule, "level": level, "at": at, "message": message, "fix": fix}


def run(open_page, url: str) -> tuple[list[dict], dict]:
    """open_page(calm) returns a fresh, settled Playwright page of the screen under test."""
    from playwright.sync_api import Error
    out, local = [], is_local(url)

    page = open_page(False)
    page.evaluate(HELPERS)
    controls = page.evaluate(LIST)[:LIMIT]
    for at in page.evaluate(MOUSE_ONLY):
        out.append(finding("mouse-only", "error", at, "looks clickable or draggable but a keyboard cannot reach it",
                           "use a real button or input, or give it a role, tabindex, and keys that end in the same state"))
    loops = page.evaluate(LOOPS)
    if len(loops) > 3:
        out.append(finding("restless", "warn", ", ".join(dict.fromkeys(loops[:4])), f"{len(loops)} endless animations run at once",
                           "keep the one that shows live state; let the rest play once, on cause"))
    unpressed = []
    for c in controls:
        handle = page.evaluate_handle("(i) => window.__feel.controls()[i]", c["i"]).as_element()
        if handle is None:
            continue
        try:
            handle.scroll_into_view_if_needed(timeout=1500)
            box = handle.bounding_box()
            face = lambda: page.evaluate("(el) => window.__feel.face(el)", handle)
            page.mouse.move(1, 1)
            page.wait_for_timeout(260)
            x, y = box["x"] + box["width"] / 2, box["y"] + box["height"] / 2
            page.mouse.move(x, y)
            page.wait_for_timeout(260)
            hover = face()
            page.mouse.down()
            page.wait_for_timeout(120)
            down = face()
            page.mouse.move(1, 1)
            page.mouse.up()
            if down == hover:
                unpressed.append(c["name"])
            page.evaluate("() => document.activeElement?.blur()")  # the press already focused it
            page.wait_for_timeout(260)
            rest = face()
            page.evaluate("(el) => el.focus({ focusVisible: true, preventScroll: true })", handle)
            page.wait_for_timeout(200)
            if page.evaluate("(el) => el.matches(':focus')", handle) and face() == rest:
                out.append(finding("no-focus", "error", c["name"], "nothing shows that the keyboard is on it",
                                   "add a :focus-visible outline with at least 3:1 contrast"))
            page.evaluate("() => document.activeElement?.blur()")
        except Error:
            continue
    if unpressed:
        out.append(finding("no-press", "warn", ", ".join(unpressed[:5]), f"{len(unpressed)} of {len(controls)} controls do not change under the finger",
                           "add an :active state: a small move toward the surface, or a darker fill, within 100 ms"))
    page.close()

    dead = 0
    if local:
        for c in controls[:CLICKS]:
            if c["link"] and not c["link"].startswith("#"):
                continue
            page = open_page(False)
            page.route("**/*", lambda route: route.continue_() if route.request.method == "GET" else route.abort())
            answered = []
            page.on("dialog", lambda d: (answered.append(1), d.dismiss()))
            page.on("popup", lambda _: answered.append(1))
            page.on("download", lambda _: answered.append(1))
            page.on("request", lambda _: answered.append(1))
            page.evaluate(HELPERS)
            page.evaluate(WATCH)
            try:
                handle = page.evaluate_handle("(i) => window.__feel.controls()[i]", c["i"]).as_element()
                handle.scroll_into_view_if_needed(timeout=1500)
                page.wait_for_timeout(500)
                answered.clear()
                before = page.evaluate("() => { window.__feelWatch.on = true; return window.__feelWatch.state(); }")
                handle.click(timeout=2500)
                page.wait_for_timeout(450)
                new = page.evaluate("() => [...window.__feelWatch.seen].some((k) => !window.__feelWatch.quiet.has(k))")
                painted = page.evaluate("() => !!document.querySelector('canvas')")
                if not (answered or new or painted) and before == page.evaluate("() => window.__feelWatch.state()"):
                    dead += 1
                    out.append(finding("dead-control", "error", c["name"], "a click changes nothing on the page",
                                       "build what it promises, or remove it"))
            except Error:
                pass  # covered, gone, or it navigated away: it answered or was not reachable, which other checks report
            page.close()

    page = open_page(True)
    page.evaluate(HELPERS)
    calm = page.evaluate(LOOPS)
    page.close()
    if calm:
        out.append(finding("loops-when-calm", "error", ", ".join(dict.fromkeys(calm[:4])), "keeps moving although the reader asked for less motion",
                           "stop it under prefers-reduced-motion and show its resting state"))
    return out, {"controls": len(controls), "pressed": len(controls) - len(unpressed), "clicked": local, "dead": dead, "loops": len(loops)}
