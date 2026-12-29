#!/usr/bin/env python3
"""slopscan - mechanical check for machine-averaged UI. Part of maxilun-craft.

Usage:
  slopscan.py <file-or-dir> [more paths]   scan UI source files
  slopscan.py <path> --json                machine-readable output
  slopscan.py <path> --strict              warnings also fail (exit 1)
  slopscan.py <path> --require-motion      screen motion requested: requires
                                           >=2 motion layers (entrance/stateful + tactile) (exit 1)
  slopscan.py <path> --require-scroll      user asked for scroll animations: missing scroll-driven
                                           or viewport-reveal motion becomes an error (exit 1)
  slopscan.py <path> --register showcase   staged/rich register: gradient, glow, glass, blobs,
                                           800-900 weight, oversize type become notes; adds
                                           discipline checks (default register: utility)
  slopscan.py --contrast <fg> <bg>         WCAG contrast of two hex colours

Scans .html .htm .css .scss .jsx .tsx .js .ts .vue .svelte .astro .gs.html .svg
Visible words in markup are also checked by maxilun-content/scripts/prose_scan.py when
that skill is installed next to this one (rules named prose-*). Locale .json files, and any
.md or .txt file named directly, get the prose rules only.
No dependencies. Exit code 1 when errors are found (or warnings with --strict).

It only finds what can be found by pattern. Structure, hierarchy and taste
need a person or a screenshot: see references/tells.md.
"""
import importlib.util
import json
import os
import re
import sys

EXT = (".html", ".htm", ".css", ".scss", ".jsx", ".tsx", ".js", ".ts",
       ".vue", ".svelte", ".astro", ".svg")
SKIP_DIRS = {"node_modules", ".git", "dist", "build", ".next", "out",
             "vendor", "coverage", ".turbo", ".cache"}

E, W, I = "error", "warn", "info"
PROSE_EXT = (".html", ".htm", ".jsx", ".tsx", ".vue", ".svelte", ".astro")
TEXT_EXT = (".md", ".mdx", ".txt", ".json")
WEIGHT = {E: 6, W: 2, I: 1}

COOL = r"(?:purple|violet|indigo|fuchsia|pink|blue|sky|cyan)"
EMOJI = re.compile(
    "[\U0001F300-\U0001FAFF\U00002600-\U000027BF\U0001F000-\U0001F2FF"
    "\U00002B50\U00002B06\U00002705\U0000274C\U00002728\U000026A1]")
SPACING_PREFIX = (r"(?:p[xytrbl]?|m[xytrbl]?|gap(?:-[xy])?|space-[xy]|"
                  r"w|h|min-w|min-h|max-h|top|left|right|bottom|inset(?:-[xy])?)")

# What a model picks when nobody chose. Matched only as the primary family, so a
# system-stack fallback like `"Segoe UI", Roboto, sans-serif` stays quiet.
# Deliberate modern UI grotesques (Plus Jakarta Sans, DM Sans, Geist, Manrope, Outfit,
# IBM Plex Sans, Figtree, Instrument Sans, Hanken Grotesk, Public Sans) are permitted.
SATURATED_FONTS = (r"Inter|Roboto|Open[ _+]Sans|Poppins|Montserrat|Lato|Nunito|Space[ _+]Grotesk|"
                   r"Urbanist|Playfair[ _+]Display|Instrument[ _+]Serif|Fraunces|Syne|"
                   r"Clash[ _+]Display|JetBrains[ _+]Mono|Fira[ _+]Code|Space[ _+]Mono")

# (id, level, regex, message, fix)
LINE_RULES = [
    ("default-font", W,
     re.compile(r"(?:font-family\s*:\s*|fontFamily\s*:\s*|family=|--[\w-]*font[\w-]*\s*:\s*|(?:sans|serif|mono|display|heading|body)\s*:\s*\[\s*)"
                r"['\"]?(?:" + SATURATED_FONTS + r")\b"
                r"|import\s*\{[^}]*\b(?:" + SATURATED_FONTS + r")\b[^}]*\}\s*from\s*['\"]next/font", re.I),
     "saturated default font (reads as machine-picked)",
     "derive the face from the Origin (SKILL.md 4.3), or state why only this product can claim it"),
    ("blur-blob", E,
     re.compile(r"\bblur-(?:2xl|3xl|\[\d{2,}px\])\b|filter\s*:\s*['\"]?blur\(\s*(?:[4-9]\d|\d{3,})px", re.I),
     "large blurred colour blob decoration (CMP-016)", "remove; show the product or an Origin object"),
    ("sparkle-icon", W,
     re.compile(r"<(?:Sparkles?|WandSparkles|Wand2|MagicWand|SparklesIcon)\b|\bi-(?:lucide|ph|mdi)[:-]sparkle", re.I),
     "sparkle or magic-wand icon (stock 'AI' signifier)", "an icon that names the action, or the verb alone"),
    ("gradient-cool", E,
     re.compile(r"(?:from|via|to)-" + COOL + r"-\d{2,3}.*(?:from|via|to)-\w+-\d{2,3}"
                r"|linear-gradient\([^)]*(?:purple|violet|indigo|#667eea|#764ba2|#[67a][0-9a-f][457][0-9a-f][ef][0-9a-f])", re.I),
     "hue-to-hue gradient in the blue/violet/pink family",
     "flat surface from the neutral ramp; accent only on the Spotlight"),
    ("gradient", W,
     re.compile(r"(?:linear|radial|conic)-gradient\([^)]*#[0-9a-f]{3,8}[^)]*#[0-9a-f]{3,8}"
                r"|\bbg-(?:gradient|linear)-to-\w+\b", re.I),
     "gradient surface", "allowed only as a small tone shift inside one neutral; otherwise flat"),
    ("gradient-text", E,
     re.compile(r"bg-clip-text|(?:-webkit-)?background-clip\s*:\s*['\"]?text|WebkitBackgroundClip\s*:\s*['\"]?text", re.I),
     "gradient-filled text", "solid text colour; hierarchy from size"),
    ("glow", E,
     re.compile(r"shadow-\[0_0_|drop-shadow-\[0_0_|shadow-" + COOL + r"-\d{3}"
                r"|(?:box-shadow|boxShadow)\s*:[^;}\n]*\b0(?:px)?\s+0(?:px)?\s+\d{2,}px[^;}\n]*(?:rgba?\((?!0,\s*0,\s*0)|#(?!000))", re.I),
     "glow or coloured shadow", "surface step + hairline; neutral shadow only for floating layers"),
    ("transition-all", W,
     re.compile(r"\btransition-all\b|(?:transition|transitionProperty)\s*:\s*['\"]?all\b", re.I),
     "transition on all properties", "name the properties (colour, opacity, transform)"),
    ("loop-motion", W,
     re.compile(r"\banimate-(?:pulse|ping|bounce)\b|animation[^;:}\n]*:\s*['\"]?[^;\n]*\binfinite\b", re.I),
     "looping animation", "keep only if the thing is really live or loading"),
    ("hover-scale", W,
     re.compile(r"hover:scale-(?!100\b)\d+|:hover\s*\{[^}]*transform\s*:\s*scale\(1\.[0-9]", re.I),
     "scale on hover", "surface or border step on hover; tiny scale-down on press"),
    ("heavy-weight", W,
     re.compile(r"\bfont-(?:extrabold|black)\b|(?:font-weight|fontWeight)\s*:\s*['\"]?[89]00\b", re.I),
     "800-900 weight", "500-600 plus size and space for hierarchy"),
    ("shout-label", W,
     re.compile(r"uppercase[^\"'`\n]*tracking-(?:wide|wider|widest)"
                r"|tracking-(?:wide|wider|widest)[^\"'`\n]*uppercase", re.I),
     "all-caps label with wide tracking", "sentence case in the secondary text role"),
    ("greeting", W,
     re.compile(r"welcome back|selamat datang kembali|selamat\s+(?:pagi|siang|sore|malam)\b|good (?:morning|afternoon|evening),", re.I),
     "greeting headline", "name the page, workspace, or period instead"),
    ("hype", W,
     re.compile(r"\b(?:supercharge|seamless(?:ly)?|unlock (?:the|your)|effortless(?:ly)?|"
                r"revolutioni[sz]e|game[- ]chang|next[- ]gen|cutting[- ]edge|ai[- ]powered|"
                r"solusi terbaik|tingkatkan produktivitas|revolusioner|tanpa batas)\b", re.I),
     "hype vocabulary", "say what it does, for whom, in the users' words"),
    ("placeholder-data", W,
     re.compile(r"lorem ipsum|john doe|jane doe|example@(?:email|example)\.com|\b123[,.]456\b|"
                r"\bcontoh\s+(?:siswa|alumni|wali|pengguna|user|guru|sekolah|warga|pasien|pelanggan)\s+[a-z0-9]\b|"
                r"\(placeholder\)|\b08\d{2}-x{3,}-x{3,}\b", re.I),
     "robotic placeholder data left in", "use names that fit the region and age of the real users, different ones on each project, and label the data as sample once on screen"),
    ("generic-button", I,
     re.compile(r">\s*(?:Submit|Click here|OK)\s*</(?:button|a)>", re.I),
     "generic button label", "verb + object, e.g. 'Simpan data siswa'"),
    ("exclaim", I,
     re.compile(r">[^<>{}]*[A-Za-z]!+\s*<"),
     "exclamation mark in interface text", "plain statement"),
    ("caps-css", I,
     re.compile(r"(?:text-transform|textTransform)\s*:\s*['\"]?uppercase", re.I),
     "uppercase transform", "confirm it is not a tracked micro-label"),
    ("viewport-leak", E,
     re.compile(r"\b(?:min-)?width\s*:\s*['\"]?100vw\b|\bw-screen\b", re.I),
     "100vw / w-screen causes horizontal scrollbar overflow on desktop (LAY-016)",
     "use width: 100% / w-full with min-w-0 on flex/grid children"),
    ("legacy-motion", W,
     re.compile(r"from\s+['\"]framer-motion['\"]"),
     "legacy monolithic 'framer-motion' import inflates client bundle",
     "use 'motion/react' with <LazyMotion features={domAnimation} strict> and m.*"),
    ("external-cdn", W,
     re.compile(r"https?://(?:cdnjs\.cloudflare\.com|unpkg\.com|cdn\.jsdelivr\.net)/", re.I),
     "unpinned external CDN script/style URL fails offline and weakens supply-chain determinism",
     "bundle dependencies locally via npm/pnpm or ./vendor assets"),
    ("state-pointer-tracking", W,
     re.compile(r"on(?:Mouse|Pointer)Move\s*=\s*\{[^}]*\bset[A-Z]\w*\("),
     "React setState inside pointer/mouse move triggers per-frame component re-renders",
     "write --mx/--my CSS custom properties directly via requestAnimationFrame"),
    ("raf-three-alloc", W,
     re.compile(r"useFrame\s*\([\s\S]{0,120}\bnew\s+THREE\.(?:Vector[234]|Matrix[34]|Quaternion|Color|Box3|Raycaster)\s*\("),
     "THREE object allocation inside animation loop causes GC frame stutter",
     "pre-allocate module-scope scratch objects outside useFrame / requestAnimationFrame"),
    ("breadcrumb-header", W,
     re.compile(r">\s*(?:Home|Dashboard|Overview|App|Pages)\s*[/›>»]\s*(?:Dashboard|Analytics|Overview|Settings|Features|Home)\s*<", re.I),
     "breadcrumb-like header on flat surface (HDR-001)", "domain-authentic masthead; keep breadcrumbs for >=3 deep hierarchies"),
    ("pill-tagline", E,
     re.compile(r"rounded-full[^\"'>]*border[^\"'>]*(?:bg-|text-)[^\"'>]*>\s*(?:[•·\|\/\*]\s*)?[A-Z0-9_\s\/-]{3,80}(?:\s*[•·\|\/\*]\s*[A-Z0-9_\s\/-]{3,80})*\s*<", re.I),
     "floating pill tagline capsule with bullets above headline (CMP-015)", "unbordered sentence-case text eyebrow or integrate context directly into headline"),
    ("pill-overload", E,
     re.compile(r"rounded-full[^>\n]*>[^<]*(?:LIVE|HOST|AI|KKTP|PIPELINE|VALID|NORMAL|AKTIF)", re.I),
     "scattered status pill badges used as micro-frames (CMP-022)", "use plain typography, tabular numbers, or a single live status indicator dot"),
    ("symmetric-kpi-strip", E,
     re.compile(r"\bgrid-cols-(?:4|5)\b[^\"'>\n]*(?:\brounded-(?:lg|xl|2xl)\b|card)", re.I),
     "symmetrical 4 or 5 KPI card strip without role differentiation (LAY-017)", "rank the metrics: let the one that matters lead (wider, alone, or as a chart) and set the rest as a quiet ledger row"),
    ("centered-hero-stack", E,
     re.compile(r"(?:text-center\b[^\n]*\b(?:items-center|mx-auto)\b[^\n]*\brounded-full|rounded-full\b[^\n]*\btext-center\b[^\n]*\b(?:items-center|mx-auto))", re.I),
     "centered hero stack with floating pill badge capsule (LAY-018)", "use an asymmetric start-aligned layout or split editorial composition"),
    ("pastel-badge", W,
     re.compile(r"(?:bg-(?:blue|indigo|sky|purple|emerald|amber|violet|teal|cyan|pink|rose)-50\b[^\"'>\n]*\brounded\b|\brounded\b[^\"'>\n]*bg-(?:blue|indigo|sky|purple|emerald|amber|violet|teal|cyan|pink|rose)-50\b)", re.I),
     "icon or badge inside a pastel rounded square (CMP-021)", "monochrome text-colour icon or clean neutral surface badge"),
    ("three-noun-eyebrow", W,
     re.compile(r">\s*[A-Za-zÀ-ÿ0-9-]{2,24}\s*(?:[·•]|&middot;|&bull;)\s*[A-Za-zÀ-ÿ0-9-]{2,24}\s*(?:[·•]|&middot;|&bull;)\s*[A-Za-zÀ-ÿ0-9-]{2,24}\s*</(?:span|p|div|small)>"),
     "generic three-noun dot-separated eyebrow taxonomy (CMP-023)",
     "replace with specific, non-redundant context or omit the eyebrow"),
    ("tiny-kicker", W,
     re.compile(r"(?:\btext-\[(?:[89]|1[01])px\]|\bfont-size\s*:\s*(?:[89]|1[01])px\b)[^\n]*(?:uppercase|tracking-|kicker|eyebrow)|(?:uppercase|tracking-|kicker|eyebrow)[^\n]*(?:\btext-\[(?:[89]|1[01])px\]|\bfont-size\s*:\s*(?:[89]|1[01])px\b)", re.I),
     "undersized eyebrow/kicker below 12px (TYPO-010)",
     "raise hero/section kickers to a readable role size (>= 12px UI, >= 14px hero) or omit"),
    ("oversized-mobile-nav", W,
     re.compile(r"<(?:nav|header)\b[^>]*class(?:Name)?\s*=\s*[\"'][^\"']*(?<![:\w-])(?:h-(?:20|24|28|32)|min-h-\[(?:7[2-9]|[89]\d|\d{3})px\])", re.I),
     "mobile navbar/header taller than 64px (LAY-015 / NAV-001)",
     "keep mobile header <= 64px (h-14 or h-16) and reserve taller heights for md:/lg: breakpoints"),
]

OFFGRID_TW = re.compile(r"(?<![\w-])-?" + SPACING_PREFIX + r"-\[(\d+(?:\.\d+)?)px\]")
OFFGRID_CSS = re.compile(r"(?:padding|margin|gap|row-gap|column-gap)(?:-\w+)?\s*:\s*([^;{}]+)", re.I)
HEX = re.compile(r"#(?:[0-9a-fA-F]{8}|[0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b")
TW_SIZE = re.compile(r"(?<![\w-])text-(xs|sm|base|lg|xl|[2-9]xl|\[\d+(?:\.\d+)?(?:px|rem)\])")
CSS_SIZE = re.compile(r"(?:font-size|fontSize)\s*:\s*['\"]?([\d.]+(?:px|rem|em))", re.I)
TW_HUE = re.compile(r"(?:bg|text|border|from|to|via|ring|fill|stroke)-"
                    r"(red|orange|amber|yellow|lime|green|emerald|teal|cyan|sky|blue|"
                    r"indigo|violet|purple|fuchsia|pink|rose)-\d{2,3}")


TOKEN_OPEN = re.compile(
    r"(?::root|@theme(?:\s+[\w-]+)*|(?:html|body)?(?:\.(?:dark|light)|\[data-(?:theme|mode)[^\]]*\])+)\s*\{", re.I)
COLOUR_LIT = re.compile(r"#(?:[0-9a-fA-F]{8}|[0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b|\b(?:oklch|hsla?)\([^)]*\)", re.I)


def _strip_drawings(text: str) -> str:
    """Remove scripts that paint on a canvas: a drawn shirt or sky has its own colours, like an image file."""
    if re.search(r"<script\b", text, re.I):
        return re.sub(r"<script\b[^>]*>(?:(?!</script>).)*?\.getContext\((?:(?!</script>).)*</script>", "", text, flags=re.I | re.S)
    if ".getContext(" in text and not re.search(r"className\s*=|<style\b", text):
        return ""
    return text


def _strip_token_blocks(text: str) -> str:
    """Remove :root, [data-theme]/.dark and Tailwind @theme blocks (brace matched); colours declared there are tokens."""
    out, pos = [], 0
    while True:
        m = TOKEN_OPEN.search(text, pos)
        if not m:
            out.append(text[pos:])
            break
        out.append(text[pos:m.start()])
        depth, i = 1, m.end()
        while i < len(text) and depth:
            depth += (text[i] == "{") - (text[i] == "}")
            i += 1
        pos = i
    return "".join(out)


def _strip_block_comments(text: str) -> str:
    """Replaces /* ... */, <!-- ... -->, and {/* ... */} comments while preserving line numbers."""
    def _blank(m: re.Match) -> str:
        return "".join("\n" if c == "\n" else " " for c in m.group(0))
    out = re.sub(r"\{/\*[\s\S]*?\*/\}", _blank, text)
    out = re.sub(r"/\*[\s\S]*?\*/", _blank, out)
    out = re.sub(r"<!--[\s\S]*?-->", _blank, out)
    return out


def is_comment(line):
    s = line.strip()
    return s.startswith(("//", "/*", "*", "<!--", "#!"))


def _rgb_hue_sat(hexc):
    h = hexc.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    if len(h) < 6:
        return None
    r, g, b = (int(h[i:i + 2], 16) / 255.0 for i in (0, 2, 4))
    mx, mn = max(r, g, b), min(r, g, b)
    d = mx - mn
    sat = 0.0 if mx == 0 else d / mx
    if d == 0:
        hue = 0.0
    elif mx == r:
        hue = 60 * (((g - b) / d) % 6)
    elif mx == g:
        hue = 60 * ((b - r) / d + 2)
    else:
        hue = 60 * ((r - g) / d + 4)
    return hue, sat


def _circular_hue_span(hues):
    if len(hues) < 2:
        return 0.0
    s = sorted(hues)
    gaps = [s[i + 1] - s[i] for i in range(len(s) - 1)] + [360.0 - s[-1] + s[0]]
    return 360.0 - max(gaps)


def _scan_svg_block(svg_text, line_offset, add, full_doc_text, standalone=True):
    """Audits standalone SVG files or inline <svg> blocks inside HTML/JSX/Vue."""
    if standalone:
        if not re.search(r"<title\b", svg_text, re.IGNORECASE):
            add("svg-missing-title", E, line_offset, "standalone SVG missing <title> element",
                "add <title id='...-title'> and <desc> inside <svg>")
        if 'role="img"' not in svg_text and "aria-hidden=" not in svg_text:
            add("svg-missing-role", E, line_offset, "standalone SVG missing role='img' or aria-hidden='true'",
                "add role='img' with aria-labelledby (or aria-hidden='true' if decorative)")

    unsafe_rx = re.compile(r"<script\b|<foreignObject\b|\bon[a-z]+\s*=|javascript:|https?://[^\s\"']+\.(?:css|woff2?|ttf|otf)", re.IGNORECASE)
    heavy_rx = re.compile(r"(?:font-weight\s*=\s*[\"']?|font-weight\s*:\s*)[89]00\b", re.IGNORECASE)
    grad_text_rx = re.compile(r"<text[^>]*?(?:fill\s*=\s*[\"']url\(|fill\s*:\s*url\()", re.IGNORECASE)
    blur_rx = re.compile(r"<feGaussianBlur[\s\S]{0,160}?stdDeviation\s*=\s*[\"']?(?:1[6-9]|[2-9]\d|\d{3,})", re.IGNORECASE)
    svg_font_rx = re.compile(r"(?:font-family\s*=\s*|font-family\s*:\s*)[\"']?(?:" + SATURATED_FONTS + r")\b", re.IGNORECASE)
    smil_rx = re.compile(r"<animate(?:Motion|Transform)?[\s\S]{0,200}?repeatCount\s*=\s*[\"']indefinite[\"']", re.IGNORECASE)

    has_reduced = bool(re.search(r"@media\s*\([^)]*prefers-reduced-motion", full_doc_text, re.I))
    for rx, rid, lvl, msg, fix in (
        (unsafe_rx, "svg-unsafe", E, "SVG contains script, foreignObject, event handler, javascript:, or external font/CSS URL",
         "keep SVG self-contained with system font stack and zero scripting"),
        (heavy_rx, "heavy-weight", W, "800-900 font-weight in SVG",
         "use 500-700 weight plus size and space for hierarchy"),
        (grad_text_rx, "gradient-text", E, "gradient-filled SVG <text> (TYPO-008)",
         "use solid ink colour with >= 4.5:1 contrast"),
        (blur_rx, "blur-blob", E, "large SVG Gaussian blur blob (CMP-016)",
         "remove blur blob; show concrete Origin geometry"),
        (svg_font_rx, "default-font", W, "saturated default font-family in SVG",
         "use system-ui stack for <img> or an Origin display face"),
    ):
        for m in rx.finditer(svg_text):
            ln = line_offset + svg_text[:m.start()].count("\n")
            add(rid, lvl, ln, msg, fix, m.group(0).splitlines()[0])

    if not has_reduced:
        for m in smil_rx.finditer(svg_text):
            ln = line_offset + svg_text[:m.start()].count("\n")
            add("loop-motion", W, ln, "infinite SMIL SVG animation without prefers-reduced-motion guard",
                "wrap animation or add @media (prefers-reduced-motion: reduce) guard", m.group(0).splitlines()[0])

    for gm in re.finditer(r"<(?:linear|radial)Gradient\b[^>]*>[\s\S]*?</(?:linear|radial)Gradient>", svg_text, re.IGNORECASE):
        stops = HEX.findall(gm.group(0))
        chroma = []
        for hx in stops:
            hs = _rgb_hue_sat(hx)
            if hs and hs[1] >= 0.25:
                chroma.append(hs[0])
        if len(chroma) >= 2 and _circular_hue_span(chroma) >= 18:
            ln = line_offset + svg_text[:gm.start()].count("\n")
            add("gradient-cool", E, ln, "chromatic multi-hue SVG gradient (CLR-001)",
                "use flat neutral surfaces or a quiet single-ramp tonal shift", gm.group(0).splitlines()[0])

    rect_dims = []
    for rm in re.finditer(r"<rect\b[^>]*>", svg_text, re.IGNORECASE):
        tag = rm.group(0)
        mw = re.search(r'\bwidth\s*=\s*["\'](\d+(?:\.\d+)?)["\']', tag)
        mh = re.search(r'\bheight\s*=\s*["\'](\d+(?:\.\d+)?)["\']', tag)
        mrx = re.search(r'\brx\s*=\s*["\'](\d+(?:\.\d+)?)["\']', tag)
        if mw and mh and mrx:
            rect_dims.append((mw.group(1), mh.group(1), mrx.group(1)))
    if rect_dims:
        from collections import Counter
        top_dim, count = Counter(rect_dims).most_common(1)[0]
        if count >= 4 and float(top_dim[0]) >= 120 and float(top_dim[1]) >= 80:
            add("symmetric-kpi-strip", E, line_offset,
                f"symmetrical {count}-card strip inside SVG ({top_dim[0]}x{top_dim[1]}, rx={top_dim[2]}) (LAY-017)",
                "replace uniform cards with an asymmetric layout or single Spotlight")


SHOWCASE_HINT = "allowed in showcase register if disciplined"
# Utility-register bans that the showcase register permits (reported as notes).
SHOWCASE_SOFT = {"gradient", "gradient-cool", "gradient-text", "glow", "blur-blob", "glass",
                 "heavy-weight", "shout-label", "caps-css", "oversize-display", "hover-scale"}

TW_HUE_DEG = {"red": 0, "orange": 30, "amber": 40, "yellow": 55, "lime": 85, "green": 130,
              "emerald": 155, "teal": 175, "cyan": 190, "sky": 200, "blue": 220,
              "indigo": 245, "violet": 265, "purple": 280, "fuchsia": 295, "pink": 330, "rose": 350}
GRAD_CALL = re.compile(r"(?:linear|radial|conic)-gradient\(([^;{}]*)", re.I)
GLOW_SHADOW = re.compile(
    r"(?:box-shadow|boxShadow|filter|drop-shadow)[^;}\n]*\b0(?:px)?\s+0(?:px)?\s+\d{2,}px\s+"
    r"(?:\d+px\s+)?(#[0-9a-fA-F]{3,8}|rgba?\([^)]*\)|hsla?\([^)]*\)|oklch\([^)]*\))", re.I)


def _showcase_pass(text, lines, findings, add):
    """Checks that only make sense when depth is allowed: it must still be disciplined."""
    # 1. one gradient family (chromatic stops must sit within a 60 degree arc)
    hues = []
    for m in GRAD_CALL.finditer(text):
        for h in HEX.findall(m.group(1)):
            r = _rgb_hue_sat(h)
            if r and r[1] > 0.25:
                hues.append(r[0])
    for m in TW_HUE.finditer(text):
        if re.match(r"(?:from|via|to)-", m.group(0)):
            hues.append(TW_HUE_DEG[m.group(1)])
    if len(hues) > 1 and _circular_hue_span(hues) > 60:
        add("gradient-families", W, 1,
            "gradients span more than one colour family (%d degree arc)" % _circular_hue_span(hues),
            "one gradient family: neutrals plus one hue; second hue only as a flat accent")
    # 2. backdrop-filter budget
    blur = len(re.findall(r"backdrop-blur|(?:backdrop-filter|backdropFilter)\s*:\s*['\"]?[^;'\"]*blur", text))
    if blur > 2:
        add("glass-budget", W, 1, "backdrop blur on %d elements (budget 2)" % blur,
            "two glass layers at most (rail plus one popover); everything else opaque or tinted")
    elif blur:
        add("glass", I, 1, "backdrop blur on %d element(s)" % blur, SHOWCASE_HINT)
    # 3. glow needs one source colour
    glow = {re.sub(r"\s+", "", g.lower()) for g in GLOW_SHADOW.findall(text)}
    glow |= {"tw-" + g for g in re.findall(r"shadow-" + COOL + r"-\d{3}", text)}
    if len(glow) > 1:
        add("glow-sources", W, 1, "%d different glow colours: no single light source" % len(glow),
            "one glow colour from the accent token, same direction everywhere")
    # 4. text over imagery needs a scrim / overlay token
    media = re.search(r"background(?:-image)?\s*:[^;}\n]*url\(|\bbg-\[url\(|<(?:img|video)\b[^>]*\b(?:absolute|object-cover|poster)", text, re.I)
    grad_bg = re.search(r"background(?:-image)?\s*:[^;}\n]*(?:linear|radial|conic)-gradient|\bbg-gradient-to-", text, re.I)
    scrim = re.search(r"scrim|overlay|bg-(?:black|slate-9\d\d)/\d+|from-black/\d+|text-shadow|--[\w-]*contrast", text, re.I)
    if (media or grad_bg) and not scrim and re.search(r"<h[1-3]\b|<p\b", text):
        ln = text[:(media or grad_bg).start()].count("\n") + 1
        add("text-over-media", W, ln, "text sits over an image or gradient with no scrim or contrast token noted",
            "add a scrim layer or --scrim token and verify 4.5:1 at the lightest region behind the text")
    # 5. oversize display type is allowed; note it once so it is a decision
    big = re.search(r"font-size\s*:\s*(?:clamp\([^)]*,\s*)?(?:\d{3,}px|(?:[89]|\d{2,})(?:\.\d+)?(?:rem|vw))", text, re.I)
    if big:
        add("oversize-display", I, text[:big.start()].count("\n") + 1,
            "oversize display type", SHOWCASE_HINT)


def _load_prose():
    """The prose rules belong to maxilun-content; without that skill the UI rules run alone."""
    here = os.path.dirname(os.path.abspath(__file__))
    target = os.path.join(here, "..", "..", "maxilun-content", "scripts", "prose_scan.py")
    if not os.path.isfile(target):
        return None
    spec = importlib.util.spec_from_file_location("maxilun_prose_scan", target)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


PROSE = _load_prose()


def scan_prose(path):
    if PROSE is None:
        return []
    try:
        with open(path, encoding="utf-8", errors="ignore") as fh:
            text = fh.read()
    except OSError:
        return []
    return [dict(f, rule="prose-" + f["rule"]) for f in PROSE.scan_text(text, path)]


def scan_file(path, register="utility", require_motion=False, require_scroll=False):
    findings, stats = [], {}
    try:
        raw_text = open(path, encoding="utf-8", errors="ignore").read()
    except OSError:
        return findings, stats
    text = _strip_block_comments(raw_text)
    lines = text.split("\n")
    is_svg = path.lower().endswith(".svg")

    def add(rule, level, ln, msg, fix, sample=""):
        findings.append({"file": path, "line": ln, "rule": rule, "level": level,
                         "message": msg, "fix": fix, "sample": sample.strip()[:90]})

    if is_svg:
        _scan_svg_block(text, 1, add, text, standalone=True)
    else:
        for svg_m in re.finditer(r"<svg\b[\s\S]*?</svg>", text, re.IGNORECASE):
            ln = text[:svg_m.start()].count("\n") + 1
            _scan_svg_block(svg_m.group(0), ln, add, text, standalone=False)

    emoji_lines, offgrid = [], []
    for n, line in enumerate(lines, 1):
        if is_comment(line):
            continue
        if is_svg:
            # Run text-level typography/hype/caps rules on SVG <text>/<style> content too.
            for rid, lvl, rx, msg, fix in LINE_RULES:
                if rid in ("hype", "greeting", "caps-css", "placeholder-data"):
                    m = rx.search(line)
                    if m:
                        add(rid, lvl, n, msg, fix, m.group(0))
        else:
            for rid, lvl, rx, msg, fix in LINE_RULES:
                m = rx.search(line)
                if m:
                    add(rid, lvl, n, msg, fix, m.group(0))
            for m in OFFGRID_TW.finditer(line):
                v = float(m.group(1))
                if v > 2 and v % 4:
                    offgrid.append((n, m.group(0)))
            for m in OFFGRID_CSS.finditer(line):
                for px in re.findall(r"(?<![\w.#-])(\d+(?:\.\d+)?)px", m.group(1)):
                    v = float(px)
                    if v > 2 and v % 4:
                        offgrid.append((n, m.group(0).strip()))
                        break
        if EMOJI.search(line):
            emoji_lines.append(n)

    if emoji_lines:
        add("emoji", E if len(emoji_lines) > 2 else W, emoji_lines[0],
            "emoji used in the interface (%d lines: %s%s)" % (
                len(emoji_lines), ", ".join(map(str, emoji_lines[:6])),
                "..." if len(emoji_lines) > 6 else ""),
            "one line-icon family, or words")
    if offgrid:
        add("off-grid", W if len(offgrid) > 3 else I, offgrid[0][0],
            "%d spacing values off the 4px grid (first: %s)" % (len(offgrid), offgrid[0][1]),
            "use steps from the spacing tokens")

    if "MAXILUN-STARTER-TOKENS" in raw_text:
        ln = raw_text[:raw_text.index("MAXILUN-STARTER-TOKENS")].count("\n") + 1
        add("starter-tokens", W, ln, "the scaffold's stand-in palette is still in place",
            "write the Brief, replace the token block from it, then delete the marker comment")

    used = {re.sub(r"\s+", "", c.lower()) for c in COLOUR_LIT.findall(_strip_token_blocks(_strip_drawings(text)))}
    if len(used) > 14:
        add("colour-sprawl", W, 1, "%d distinct colours hard-coded outside token blocks" % len(used),
            "reduce to ramp roles + one accent + status; declare colours as tokens; do not delete tokens to pass")
    hues = set(TW_HUE.findall(text))
    if len(hues) > 4:
        add("hue-sprawl", W, 1, "%d colour families used (%s)" % (len(hues), ", ".join(sorted(hues))),
            "one accent; categorical colour only as small marks")
    sizes = set(TW_SIZE.findall(text)) | set(CSS_SIZE.findall(text))
    if len(sizes) > 6:
        add("size-sprawl", W, 1, "%d distinct font sizes" % len(sizes),
            "at most six sizes from one ratio")
    blur = len(re.findall(r"backdrop-blur|(?:backdrop-filter|backdropFilter)\s*:\s*['\"]?blur", text))
    if blur > 2 and register == "utility":
        add("glass", W, 1, "backdrop blur used %d times" % blur,
            "solid surfaces; blur only behind one floating layer")
    big_r = len(re.findall(r"\brounded-(?:2xl|3xl)\b|(?:border-radius|borderRadius)\s*:\s*['\"]?(?:1[6-9]|[23]\d)px", text))
    if big_r >= 8:
        add("radius-monotony", W, 1, "large radius repeated %d times" % big_r,
            "one radius decision from the Voice; nested radius = outer - padding")
    pills = len(re.findall(r"\brounded-full\b|(?:border-radius|borderRadius)\s*:\s*['\"]?(?:9999px|999px|50rem)", text))
    if pills > 4:
        add("pill-overload", E if pills >= 5 else W, 1, "fully rounded pill shape used %d times (CMP-022)" % pills,
            "one radius decision; pills only for tags and toggles, maximum 2 per screen")

    # Multiline Centered Hero Stack: text-center with mx-auto followed by rounded-full and h1
    m_hero = re.search(r"text-center[^\n]*mx-auto[\s\S]{0,400}?rounded-full[\s\S]{0,400}?<h1", text, re.I)
    if m_hero and not any(f["rule"] == "centered-hero-stack" for f in findings):
        ln = text[:m_hero.start()].count("\n") + 1
        add("centered-hero-stack", E, ln,
            "monotonous centered hero stack with floating pill capsule (LAY-018)",
            "use an asymmetric start-aligned layout or split editorial composition", m_hero.group(0)[:80])

    # Tagline pill capsule with explicit eyebrow markers (•, //, STANDAR, SAAS) rather than benign version chips.
    for m in re.finditer(r"rounded-full[^>]*>[\s\S]{0,250}?(?:STANDAR|MULTI-TENANT|SAAS|\b[A-Z0-9_\/-]{4,}\s*\/\/\s*[A-Z0-9_\/-]{4,})[\s\S]{0,100}?<\/(?:div|span)>", text, re.I):
        if len(m.group(0)) < 350:
            ln = text[:m.start()].count("\n") + 1
            if not any(f["rule"] == "pill-tagline" and f["line"] == ln for f in findings):
                add("pill-tagline", E, ln, "floating pill tagline capsule above headline (CMP-015)",
                    "unbordered sentence-case text eyebrow or integrate context directly into headline", m.group(0)[:80])

    m_pill = re.search(r"rounded-full[^>]*>\s*(?:[•·\|\/\*]\s*[A-Z0-9_\s\/-]{3,80}|[A-Z0-9_-]{3,}\s*//\s*[A-Z0-9_-]{3,})\s*</", text, re.I)
    if m_pill and not any(f["rule"] == "pill-tagline" for f in findings):
        ln = text[:m_pill.start()].count("\n") + 1
        add("pill-tagline", E, ln, "floating pill tagline capsule above headline (CMP-015)",
            "unbordered sentence-case text eyebrow or integrate context directly into headline", m_pill.group(0)[:80])

    white_cards = sum(
        1 for ln_str in lines
        if re.search(r"\bbg-white\b", ln_str)
        and re.search(r"\brounded-(?:lg|xl|2xl|3xl)\b", ln_str)
        and re.search(r"\bborder(?:-(?:gray|slate|zinc|neutral|stone)-(?:100|200|300))?\b|\bshadow-(?:sm|md|lg)\b", ln_str)
    )
    if white_cards > 3:
        add("white-box-monoculture", E if white_cards >= 4 else W, 1,
            "%d generic white rounded cards with light borders/shadows (LAY-014)" % white_cards,
            "declare an authentic archetype (e.g. Technical Ledger, Deep Space Obsidian, Swiss High-Contrast); avoid generic white boxes on light-gray background")

    # Multiline Symmetric 4/5 KPI Card Strip (LAY-017) — covers both rounded cards and flat divide-x stat strips
    for m_kpi in re.finditer(r"\b(?:md:|lg:|xl:)?grid-cols-(?:4|5)\b[\s\S]{0,650}", text, re.I):
        window = m_kpi.group(0)
        if not re.search(r"\bcol-span-(?:2|3|4|5|6|7|8)\b", window):
            card_children = len(re.findall(r"\brounded-(?:lg|xl|2xl|3xl)\b[^\"'>]*(?:p-|border|bg-|shadow)", window))
            flat_stat_strip = (
                bool(re.search(r"\bdivide-x\b", window))
                and bool(re.search(r"tabular-nums|%|Rp\s|\btext-(?:xl|2xl|3xl)\b", window))
            )
            if (card_children >= 2 or flat_stat_strip) and not any(f["rule"] == "symmetric-kpi-strip" for f in findings):
                ln = text[:m_kpi.start()].count("\n") + 1
                add("symmetric-kpi-strip", E, ln,
                    "symmetrical 4 or 5 KPI strip across equal columns (LAY-017)",
                    "rank the metrics: let the one that matters lead (wider, alone, or as a chart) and set the rest as a quiet ledger row",
                    window.splitlines()[0][:80])

    # Decorative colored accent stripe on white cards (border-l-4 / border-t-4 AI card cliché)
    if not is_svg:
        m_stripe = re.search(
            r"(?:bg-white|rounded-(?:lg|xl|2xl))[^\"'\n>]*\bborder-[lt]-(?:4|\[[3-6]px\])\b|"
            r"\bborder-[lt]-(?:4|\[[3-6]px\])\b[^\"'\n>]*(?:bg-white|rounded-(?:lg|xl|2xl))|"
            r"\.(?:card|panel|kpi|stat|login)[^\{]{0,40}\{[^\}]{0,260}border-(?:left|top)\s*:\s*[3-6]px\s+solid\b",
            text, re.I,
        )
        if m_stripe:
            ln = text[:m_stripe.start()].count("\n") + 1
            add("accent-border-stripe", W, ln,
                "decorative thick left/top accent border stripe on white card (AI template cliché)",
                "use tonal surface elevation, typography weight, or spacing hierarchy instead of colored card stripes",
                m_stripe.group(0).splitlines()[0][:80])

        # Editorial serif on operational / government / school / admin dashboards
        is_dashboard_view = bool(re.search(
            r"\b(?:dasbor|dashboard|sidebar|anggaran|verifikasi|rekap|ekspor|kpi|admin|agenda|operator|layanan|siswa)\b", text, re.I
        ))
        m_serif_dash = re.search(
            r"(?:(?:font-family|fontFamily)\s*:\s*[^;\n}]*(?:Georgia|Times New Roman|Merriweather|Newsreader|Source Serif|Literata|Bitter|Lora|PT Serif|Playfair|Libre Baskerville|EB Garamond|Crimson)|"
            r"\bfont-serif\b)",
            text, re.I,
        )
        if is_dashboard_view and m_serif_dash:
            ln = text[:m_serif_dash.start()].count("\n") + 1
            add("serif-dashboard-cliche", W, ln,
                "editorial serif font used on an operational/admin dashboard or KPI screen",
                "use crisp institutional sans-serif (IBM Plex Sans, Public Sans, Libre Franklin, Figtree, Hanken Grotesk, Plus Jakarta Sans) + tabular-nums; reserve serifs for editorial/publication products",
                m_serif_dash.group(0)[:80])

        # Monospace abused on body paragraphs, subtitles, or editorial/step tags (AI archive cliché)
        m_mono_prose = re.search(
            r"<p\b[^>]*\bfont-mono\b[^>]*>([^<]{24,})</p>|"
            r"<(?:div|span|small|figcaption)\b[^>]*\bfont-mono\b[^>]*>([A-Za-z][^<>{}\n]{35,})</(?:div|span|small|figcaption)>",
            text, re.I,
        )
        if m_mono_prose:
            ln = text[:m_mono_prose.start()].count("\n") + 1
            add("mono-prose-abuse", W, ln,
                "monospace font applied to prose paragraph or subtitle (reads like raw AI wireframe)",
                "use the UI sans-serif family for paragraphs/subtitles; reserve monospace strictly for IDs, code, or tabular numeric tokens",
                m_mono_prose.group(0).splitlines()[0][:80])

        m_mono_tag = re.search(
            r"<(?:span|div|p|small|a|button|label)\b[^>]*\bfont-mono\b[^>]*>[^<]{0,60}"
            r"(?:Tahap\s*0?\d|Step\s*0?\d|Indeks\s+\w+|Atlas\s+\w+|0[1-4]\s+[A-Za-z]{3,}|[A-Z]{3,}\s*[·•/]\s*[A-Z]{3,})",
            text, re.I,
        )
        if m_mono_tag:
            ln = text[:m_mono_tag.start()].count("\n") + 1
            add("mono-tag-cliche", W, ln,
                "monospace numbered eyebrow or archive tag cliché (e.g. 'Tahap 01', '01 Ringkasan', 'Indeks Dasbor')",
                "use clean UI sans-serif for navigation, section labels, and status pills; keep monospace strictly for raw IDs, code, or tabular figures",
                m_mono_tag.group(0).splitlines()[0][:80])

        # Crowded horizontal topbar (>= 7 interactive controls in one top header/nav row)
        for m_hdr in re.finditer(r"<(?:header|nav)\b([^>]*)>([\s\S]{0,2800}?)</(?:header|nav)>", text, re.I):
            h_attrs, h_body = m_hdr.group(1), m_hdr.group(2)
            if re.search(r"\b(?:flex-col|sidebar|w-64|w-60|w-56)\b", h_attrs, re.I):
                continue
            ctrl_count = len(re.findall(r"<(?:a|button|Link|NavLink)\b", h_body))
            if ctrl_count >= 7 and not any(f["rule"] == "topbar-crowding" for f in findings):
                ln = text[:m_hdr.start()].count("\n") + 1
                add("topbar-crowding", W, ln,
                    f"horizontal topbar crowds {ctrl_count} interactive items in one row (risks text overlap & clipping)",
                    "apps with >= 5 navigation routes + account/utility controls must use a collapsible left sidebar rail",
                    m_hdr.group(0).splitlines()[0][:80])

        # Grid-paper background & brutalist wireframe cliché on operational/public apps
        is_login_view = bool(re.search(r"\b(?:masuk|login|sign\s*in|kata\s*sandi|password|portal\s*masuk)\b", text, re.I))
        # Flag competing reading tasks for visual review. Required notices may be justified.
        if re.search(r"<form\b", text, re.I) and re.search(r"""<input\b[^>]*\btype\s*=\s*['"]password['"]""", text, re.I):
            for aside in re.finditer(r"<aside\b[^>]*>(.*?)</aside>", text, re.I | re.S):
                visible = re.sub(r"<details\b.*?</details>", "", aside[1], flags=re.I | re.S)
                blocks = len(re.findall(r"<(?:p|li|h[2-6])\b", visible, re.I))
                if blocks >= 6 and len(re.sub(r"<[^>]+>|\s+", "", visible)) >= 160:
                    add("auth-copy-wall", W, text.count("\n", 0, aside.start()) + 1,
                        f"{blocks} text blocks alongside a password form may compete with sign-in",
                        "inspect the first viewport, keep required notices visible and move unrelated help to its audience")
                    break
        has_grid_paper = bool(re.search(
            r"linear-gradient\([^)]*1px,\s*transparent\s+1px\)|background-size\s*:\s*(?:16|20|24|28|32|40)px\s+(?:16|20|24|28|32|40)px",
            text, re.I,
        ))
        has_stark_black_cta = bool(re.search(
            r"<button\b[^>]*\b(?:bg-black|bg-neutral-950|bg-zinc-950|bg-\[#111|#000\])",
            text, re.I,
        ))
        if is_dashboard_view and has_grid_paper and has_stark_black_cta:
            add("brutalist-wireframe-cliche", W, 1,
                "grid-paper background + stark black CTA on operational/public app (AI brutalist wireframe cliché)",
                "use a cohesive institutional accent colour, soft two-layer neutral surface elevation, and crisp sans-serif hierarchy",
                "grid-paper + bg-black CTA")
        if (is_dashboard_view or is_login_view) and has_grid_paper:
            add("grid-paper-cliche", E, 1,
                "decorative graph-paper grid lines behind operational dashboard or login panel (AI paper-archive cliché)",
                "use a crisp neutral software canvas (#F6F7F9 / white sheet) with clean typographic hierarchy instead of grid-paper textures",
                "graph-paper linear-gradient / background-size grid")

        # Filter bar bloated inside a padded rounded card on dashboards (token-agnostic, order-agnostic)
        if is_dashboard_view:
            for m_fcard in re.finditer(r"<(?:div|section|form)\b([^>]*)>([\s\S]{0,1400}?)</(?:div|section|form)>", text, re.I):
                f_attrs, f_body = m_fcard.group(1), m_fcard.group(2)
                has_card_surface = bool(re.search(r"\b(?:bg-white|bg-card|bg-surface|bg-paper|bg-\[var\(|surface-card)\b", f_attrs, re.I))
                has_card_radius = bool(re.search(r"\brounded-(?:xl|2xl|3xl)\b", f_attrs, re.I))
                has_card_pad = bool(re.search(r"\b(?:p-(?:4|5|6|8)|py-(?:4|5|6)|px-(?:5|6|8)|shadow-(?:sm|md|lg))\b", f_attrs, re.I))
                select_cnt = len(re.findall(r"<select\b", f_body, re.I))
                input_cnt = len(re.findall(r"<input\b", f_body, re.I))
                if has_card_surface and has_card_radius and has_card_pad and (select_cnt >= 2 or (select_cnt >= 1 and input_cnt >= 1)):
                    ln = text[:m_fcard.start()].count("\n") + 1
                    add("filter-card-bloat", E, ln,
                        "dashboard filter bar wrapped in a heavy padded rounded card pushes primary data below the fold",
                        "tear down the filter card wrapper into a compact single-row inline toolbar so primary charts/tables sit above the 720px fold",
                        m_fcard.group(0).splitlines()[0][:80])
                    break

        # Nested bordered rounded cards inside a bordered rounded card (box-soup cliché)
        for m_outer in re.finditer(r"<(?:section|div|article)\b([^>]*)>", text, re.I):
            o_attrs = m_outer.group(1)
            o_rounded = bool(re.search(r"\brounded-(?:xl|2xl|3xl)\b", o_attrs, re.I))
            o_border = bool(re.search(r"\bborder(?:\b|-(?:gray|slate|zinc|neutral|stone|\[))|\bring-1\b", o_attrs, re.I))
            o_surface = bool(re.search(r"\b(?:bg-white|bg-card|bg-surface|bg-paper|bg-\[var\(|surface-card)\b", o_attrs, re.I))
            if not (o_rounded and o_border and o_surface):
                continue
            window = text[m_outer.end():m_outer.end() + 2000]
            stop_m = re.search(r"</(?:section|main)>", window, re.I)
            if stop_m:
                window = window[:stop_m.start()]
            inner_cards = 0
            for m_in in re.finditer(r"<(?:div|article|li|button)\b([^>]*)>", window, re.I):
                i_attrs = m_in.group(1)
                if (
                    re.search(r"\brounded-(?:lg|xl|2xl)\b", i_attrs, re.I)
                    and re.search(r"\bborder(?:\b|-(?:gray|slate|zinc|neutral|stone|\[))", i_attrs, re.I)
                    and re.search(r"\b(?:p-(?:3|4|5|6)|py-(?:3|4|5)|px-(?:4|5|6))\b", i_attrs, re.I)
                ):
                    inner_cards += 1
            has_map_loop = bool(re.search(r"\.map\s*\(", window))
            if (inner_cards >= 2 or (has_map_loop and inner_cards >= 1)) and not any(f["rule"] == "nested-cards" for f in findings):
                ln = text[:m_outer.start()].count("\n") + 1
                add("nested-cards", E, ln,
                    "bordered rounded cards nested inside an outer bordered rounded card (box-soup AI layout)",
                    "flatten to one elevated container with hairline divide-y rows and zero double borders",
                    m_outer.group(0)[:80])
                break

        # Fake scroll gimmick chrome (Back-to-top floating pills, scroll-% badges, numbered dashboard index bars, login step timelines)
        if is_dashboard_view or is_login_view:
            m_gimmick = (
                re.search(r"fixed\b[^\"'>]*bottom-[^\"'>]*>[\s\S]{0,180}(?:Ke atas|Back to top|Scroll to top)", text, re.I)
                or re.search(r"(?:scrollPercent|scrollPct|scrollProgress)[\s\S]{0,60}%", text, re.I)
                or (is_dashboard_view and re.search(r"Indeks Dasbor|01\s+\w+[\s\S]{0,220}02\s+\w+[\s\S]{0,220}03\s+\w+", text, re.I))
                or (is_login_view and re.search(r"Tahap\s*0?1[\s\S]{0,600}Tahap\s*0?2|Step\s*0?1[\s\S]{0,600}Step\s*0?2", text, re.I))
            )
            if m_gimmick:
                ln = text[:m_gimmick.start()].count("\n") + 1
                add("scroll-gimmick-chrome", E, ln,
                    "fake scroll gimmick chrome (floating 'Ke atas' pill, scroll % badge, numbered dashboard jump-bar, or marketing 01/02/03 timeline on login)",
                    "keep scroll choreography invisible and organic: subtle 2px top progress hairline, sticky table header shadow on scroll, and clean whileInView row/section reveals without extra widgets",
                    m_gimmick.group(0).splitlines()[0][:80])

        # 50/50 split login cliché with 3 static stat numbers on a solid wall (grid or flex agnostic)
        has_split_shell = bool(re.search(
            r"\b(?:lg:|md:|xl:)?grid-cols-(?:2|\[[^\]]+fr[^\]]+\])\b|"
            r"\b(?:lg:|md:)?col-span-(?:5|6|7)\b[\s\S]{0,1200}?\b(?:lg:|md:)?col-span-(?:5|6|7)\b|"
            r"\b(?:lg:|md:)?flex-row\b[\s\S]{0,600}?\b(?:lg:|md:)?w-1/2\b",
            text, re.I,
        ))
        has_three_stat_row = bool(re.search(r"\bgrid-cols-3\b", text)) or (
            len(re.findall(r"class(?:Name)?=[\"'][^\"']*\btext-(?:2xl|3xl|4xl)\b[^\"']*[\"'][^>]*>\s*\d[\d.,]*\s*<", text)) >= 3
        )
        if is_login_view and has_split_shell and has_three_stat_row:
            m_ls = re.search(r"\bgrid-cols-3\b|\btext-(?:2xl|3xl|4xl)\b", text)
            ln = text[:m_ls.start()].count("\n") + 1 if m_ls else 1
            add("login-split-stat-cliche", E, ln,
                "generic 50/50 split login with 3 static stat counters on a solid wall (stock AI auth template)",
                "replace the 50/50 solid wall + 3 stat numbers with a focused staged auth canvas or a live domain artifact (interactive map/illustration)",
                "split login + 3 static stat counters")

        # Sterile naked centered white-box login floating on a plain gray/white void (Shadcn boilerplate)
        if is_login_view and not is_dashboard_view and not has_split_shell and re.search(r"<form\b", text, re.I):
            has_centered_box = bool(
                re.search(r"\b(?:items-center|justify-center|mx-auto)\b", text)
                and re.search(r"\bmax-w-(?:xs|sm|md|lg|\[\d{3}px\])\b", text)
                and re.search(r"\b(?:bg-white|bg-card|bg-surface)\b", text)
            )
            has_visual_stage = bool(
                re.search(r"viewBox=[\"']0\s+0\s+(?:[1-9]\d{2,}|[5-9]\d)\b", text, re.I)
                or re.search(r"<(?:img|canvas|video)\b|backdrop-blur|(?:linear|radial)-gradient\(|bg-gradient-to-|bg-linear-to-|bg-(?:slate|zinc|neutral|stone|emerald|teal|indigo|blue)-9(?:00|50)\b|bg-\[#0|bg-\[#1", text, re.I)
            )
            if has_centered_box and not has_visual_stage:
                add("sterile-centered-auth", E, 1,
                    "sterile centered white login card on a bare flat gray/white void with zero visual staging (stock boilerplate)",
                    "stage the login using references/creative-dashboard-archetypes.md (Archetype E): bespoke inline SVG domain illustration/schematic, single-family radial lighting, rich surface depth, and -webkit-autofill styling",
                    "centered white login box without visual staging")

    # Multiline Symmetric 3-Card Triad (LAY-008)
    for m_tri in re.finditer(r"\b(?:md:|lg:)?grid-cols-3\b[\s\S]{0,800}", text, re.I):
        window = m_tri.group(0)
        first_line = window.splitlines()[0]
        if "tablist" in first_line or "<dl" in first_line:
            continue
        if not re.search(r"\bcol-span-(?:2|4|6|8)\b", window):
            tri_cards = len(re.findall(r"\brounded-(?:xl|2xl|3xl)\b[^\"'>]*(?:p-|border|bg-|shadow)", window))
            if tri_cards >= 3 and not any(f["rule"] == "symmetric-triad" for f in findings):
                ln = text[:m_tri.start()].count("\n") + 1
                add("symmetric-triad", W, ln,
                    "symmetrical 3-card triad without role differentiation (LAY-008)",
                    "let the content ranking decide: a comparison table, master-detail split, or one lead item with the rest secondary",
                    first_line[:80])

    # Multiline JSX/HTML generic action button detection
    for m_btn in re.finditer(r"<(?:button|a)\b[^>]*>\s*(?:Submit|Click here|OK)\s*</(?:button|a)>", text, re.I):
        ln = text[:m_btn.start()].count("\n") + 1
        if not any(f["rule"] == "generic-button" and f["line"] == ln for f in findings):
            add("generic-button", I, ln, "generic button label", "verb + object, e.g. 'Simpan data siswa'", m_btn.group(0)[:80])

    choreo_rx = re.compile(
        r"@keyframes\s+\w+|staggerChildren|beforeChildren|\bAnimatePresence\b|\binitial\s*=\s*(?:\{\{|[\"'])|\bvariants\s*=\s*\{|\bwhileInView\s*=|\banimate-\[|gsap\.(?:from|fromTo|to|timeline)\s*\(",
        re.I,
    )
    # A static layout, easing token or GPU hint cannot establish a state change.
    stateful_rx = re.compile(
        r"\blayoutId\s*=|\b(?:useSpring|useMotionValue|useAnimationControls|startViewTransition)\s*\(|<ViewTransition\b|"
        r"data-\[state=open\]:animate-|transition\s*:\s*grid-template-rows\b",
        re.I,
    )
    tactile_ctrl_rx = re.compile(
        r"active:scale-|\bwhileTap\s*=|\bwhileHover\s*=|hover:-translate-y-|hover:translate-y-|dragConstraints",
        re.I,
    )
    scroll_rx = re.compile(
        r"\bwhileInView\s*=|\buseScroll\s*\(|\buseTransform\s*\(|\bScrollTrigger\b|\bIntersectionObserver\b|"
        r"animation-timeline\s*:\s*(?:view|scroll)\(|scroll-timeline-name\s*:|view-timeline-name\s*:|data-scroll-reveal",
        re.I,
    )
    has_choreo = bool(choreo_rx.search(text))
    has_stateful = bool(stateful_rx.search(text))
    has_tactile_ctrl = bool(tactile_ctrl_rx.search(text))
    # CSS commonly puts the transition on the base rule so release also animates.
    if "transition" in text or "animation" in text:
        animated = set()
        state_rx = re.compile(r"\[(?:aria-(?:busy|expanded|pressed|selected|invalid|checked)|data-state)\b[^\]]*\]|:checked\b")
        press_rx = re.compile(r":(?:active|focus-visible|focus-within)\b")
        controls = []
        for rule in re.finditer(r"(?:^|(?<=[{}>]))([^{}<>]*)\{([^{}]*)\}", text):
            header, body = rule.groups()
            transition = re.search(r"\b(?:transition|animation)(?:-duration)?\s*:\s*(?!none\b|0m?s\b)\S", body)
            for selector in map(str.strip, header.split(",")):
                if transition:
                    animated.add(selector)
                if state_rx.search(selector) or press_rx.search(selector):
                    controls.append(selector)
        for selector in controls:
            base = press_rx.sub("", state_rx.sub("", selector)).strip()
            if selector in animated or (base and base in animated):
                has_stateful |= bool(state_rx.search(selector))
                has_tactile_ctrl |= bool(press_rx.search(selector))
    has_scroll = bool(scroll_rx.search(text))
    has_tactile = has_choreo or has_stateful or has_tactile_ctrl or has_scroll
    has_deep_motion = has_tactile_ctrl and (has_choreo or has_stateful)

    is_interactive_view = bool(re.search(r"<button|<a\s|<input|onClick", text)) and len(lines) >= (12 if require_motion else 45)
    if is_interactive_view and path.lower().endswith((".tsx", ".jsx", ".vue", ".svelte", ".html")):
        if not has_tactile:
            add("shallow-motion", E if require_motion else I, 1,
                "no tactile micro-interactions or motion primitives found in an interactive screen"
                + (" (--require-motion active)" if require_motion else ""),
                "load ../maxilun-motion/references/ui-motion-recipes.md and composable-motion-primitives.md to add compositor-only motion with prefers-reduced-motion")
        elif require_motion and not has_deep_motion:
            missing = []
            if not (has_choreo or has_stateful):
                missing.append("state transition or purposeful entrance")
            if not has_tactile_ctrl:
                missing.append("tactile pointer feedback (active:scale-, whileTap/whileHover, hover:-translate-y)")
            add("insufficient-motion-depth", E, 1,
                "requested motion lacks a control response or a distinct state/entrance transition",
                "add at least 2 motion layers including entrance/stateful transitions: " + "; ".join(missing))

    has_heavy_motion = bool(re.search(r"@keyframes\b|\bmotion\.|\bm\.[a-z]+\b|\bgsap\.|\bScrollTrigger\b|\banimate-(?:pulse|bounce|spin|ping)", text))
    has_gsap = bool(re.search(r"\bgsap\.(?:to|from|fromTo|timeline|matchMedia)\s*\(|\bScrollTrigger\.create\s*\(", text))
    has_three = bool(re.search(r"@react-three/fiber|\bnew\s+THREE\.WebGLRenderer|\buseGLTF\b", text))

    stats["motion"] = bool(re.search(r"(?:transition\s*:|@keyframes\b|\banimate-(?:pulse|ping|bounce|spin)|\bmotion\.|\bgsap\.)", text))
    stats["heavy_motion"] = has_heavy_motion
    stats["tactile_motion"] = has_tactile
    stats["motion_choreo"] = has_choreo
    stats["motion_stateful"] = has_stateful
    stats["motion_tactile_ctrl"] = has_tactile_ctrl
    stats["motion_scroll"] = has_scroll
    stats["reduced"] = bool(re.search(r"@media\s*\([^)]*prefers-reduced-motion|motion-reduce:|motion-safe:|"
                                      r"useReducedMotion|reducedMotion", text))
    stats["interactive"] = bool(re.search(r"<button|<a\s|<input|onClick", text))
    stats["focus"] = bool(re.search(r"focus-visible|:focus|focus:", text))
    stats["tokens"] = bool(re.search(r"--[\w-]+\s*:|@theme|theme\.extend|tailwind\.config", text))

    ext_low = path.lower()
    if ext_low.endswith((".tsx", ".jsx", ".vue", ".svelte", ".html", ".htm")) and has_heavy_motion and not stats["reduced"]:
        add("no-reduced-motion", W, 1,
            "component/view defines keyframes, Motion, or GSAP without prefers-reduced-motion / useReducedMotion handling",
            "add useReducedMotion(), motion-reduce:, or @media (prefers-reduced-motion: reduce)")
    if ext_low.endswith((".tsx", ".jsx", ".ts", ".js")) and has_gsap and not re.search(r"gsap\.context\s*\(|\bctx\.revert\s*\(|\.kill\s*\(", text):
        add("gsap-no-cleanup", W, 1,
            "GSAP / ScrollTrigger initialized without gsap.context() / revert() cleanup",
            "wrap triggers in gsap.context() inside useLayoutEffect and call ctx.revert() on unmount")
    if ext_low.endswith((".tsx", ".jsx", ".ts", ".js")) and has_three and not re.search(r"\.dispose\s*\(|webglcontextlost", text):
        add("r3f-no-cleanup", W, 1,
            "Three.js / R3F scene missing GPU .dispose() cleanup or webglcontextlost handler",
            "traverse and dispose geometries/materials/textures on unmount and handle webglcontextlost")

    # Permanent will-change GPU leak (JURY-003)
    m_wc = re.search(r"\bwill-change-(?:transform|contents|scroll)\b|\bwill-change\s*:\s*(?!auto\b)[a-z,\s-]+", text, re.I)
    if m_wc and not re.search(r"will-change\s*:\s*auto|willChange\s*=\s*['\"]auto['\"]|transitionend|Animation\.finished", text, re.I):
        ln = text[:m_wc.start()].count("\n") + 1
        add("permanent-will-change", W, ln,
            "permanent will-change without auto reset can exhaust mobile GPU memory (JURY-003)",
            "apply will-change only while animating and reset to auto on transitionend / Animation.finished",
            m_wc.group(0))

    # Missing font-display on @font-face or Google Fonts link (TYPO-010)
    for m_ff in re.finditer(r"@font-face\s*\{[^}]*\}", text, re.I | re.S):
        if not re.search(r"\bfont-display\s*:", m_ff.group(0), re.I):
            ln = text[:m_ff.start()].count("\n") + 1
            add("missing-font-display", W, ln,
                "@font-face missing font-display descriptor causes invisible text (FOIT) (TYPO-010)",
                "add font-display: swap (or optional) inside @font-face")
            break
    for m_gf in re.finditer(r"https?://fonts\.googleapis\.com/css2?\?[^\"'\s)>]+", text, re.I):
        if "display=" not in m_gf.group(0).lower():
            ln = text[:m_gf.start()].count("\n") + 1
            add("missing-font-display", W, ln,
                "Google Fonts URL missing &display=swap causes invisible text (FOIT) (TYPO-010)",
                "append &display=swap to the font stylesheet URL", m_gf.group(0)[:80])
            break

    if register == "showcase":
        _showcase_pass(text, lines, findings, add)
        for f in findings:
            if f["rule"] in SHOWCASE_SOFT and f["level"] in (W, E):
                f["level"] = I
                f["fix"] = SHOWCASE_HINT

    return findings, stats


def collect(paths):
    files = []
    for p in paths:
        if os.path.isfile(p):
            files.append(p)
        elif os.path.isdir(p):
            for root, dirs, names in os.walk(p):
                dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
                for nm in names:
                    wording = PROSE and nm.lower().endswith(".json") and PROSE.is_wording_file(
                        os.path.join(os.path.relpath(root, p), nm))
                    if (wording or nm.lower().endswith(EXT)) and not nm.endswith(".min.js") \
                            and not nm.endswith(".min.css"):
                        files.append(os.path.join(root, nm))
        else:
            print("not found: %s" % p, file=sys.stderr)
    return sorted(files)


def lum(hexc):
    h = hexc.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    if len(h) < 6:
        raise ValueError(hexc)
    ch = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    ch = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in ch]
    return 0.2126 * ch[0] + 0.7152 * ch[1] + 0.0722 * ch[2]


def contrast(fg, bg):
    a, b = sorted((lum(fg), lum(bg)), reverse=True)
    return (a + 0.05) / (b + 0.05)


def _arg_value(argv, flag, default):
    for i, a in enumerate(argv):
        if a == flag and i + 1 < len(argv):
            return argv[i + 1]
        if a.startswith(flag + "="):
            return a.split("=", 1)[1]
    return default


def main(argv):
    if hasattr(sys.stdout, "reconfigure"):
        try:
            sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass
    register = _arg_value(argv, "--register", "utility")
    if register not in ("utility", "showcase"):
        print("usage: --register {utility,showcase}")
        return 2
    if "--register" in argv:
        i = argv.index("--register")
        argv = argv[:i] + argv[i + 2:]
    argv = [a for a in argv if not a.startswith("--register=")]
    if "--contrast" in argv:
        i = argv.index("--contrast")
        try:
            r = contrast(argv[i + 1], argv[i + 2])
        except (IndexError, ValueError):
            print("usage: slopscan.py --contrast <fg hex> <bg hex>")
            return 2
        verdict = ("passes text (AA)" if r >= 4.5 else
                   "passes large text / UI only" if r >= 3 else "fails")
        print("%.2f:1  %s" % (r, verdict))
        return 0 if r >= 4.5 else 1

    as_json, strict = "--json" in argv, "--strict" in argv
    require_motion, require_scroll = "--require-motion" in argv, "--require-scroll" in argv
    paths = [a for a in argv if not a.startswith("--")]
    if not paths:
        print(__doc__)
        return 2
    files = collect(paths)
    if not files:
        print("no UI source files found")
        return 2

    text_files = [f for f in files if f.lower().endswith(TEXT_EXT)]
    files = [f for f in files if f not in text_files]
    if text_files and PROSE is None:
        print("prose rules unavailable: install maxilun-content next to maxilun-craft", file=sys.stderr)
        if not files:
            return 2

    findings, agg = [], {"motion": False, "tactile_motion": False, "motion_choreo": False,
                         "motion_stateful": False, "motion_tactile_ctrl": False, "motion_scroll": False,
                         "reduced": False, "interactive": False, "focus": False, "tokens": False}
    for f in files:
        fs, st = scan_file(f, register, require_motion=require_motion, require_scroll=require_scroll)
        findings += fs
        if f.lower().endswith(PROSE_EXT) or (PROSE and PROSE.is_wording_file(f)):
            # The older hype rule covers some of the same phrases; report each line once.
            hype = {x["line"] for x in fs if x["rule"] == "hype"}
            findings += [x for x in scan_prose(f) if not (x["rule"] == "prose-hype" and x["line"] in hype)]
        for k in agg:
            agg[k] = agg[k] or st.get(k, False)

    for f in text_files:
        findings += scan_prose(f)

    def project(rule, level, msg, fix):
        findings.append({"file": "(project)", "line": 0, "rule": rule, "level": level,
                         "message": msg, "fix": fix, "sample": ""})
    no_ui = all(f.lower().endswith(".svg") for f in files)
    has_per_file_rm_warn = any(f["rule"] == "no-reduced-motion" for f in findings)
    has_project_deep_motion = agg["motion_tactile_ctrl"] and (agg["motion_choreo"] or agg["motion_stateful"])
    if not no_ui and require_motion and agg["interactive"] and not has_project_deep_motion:
        if not any(f["rule"] in ("shallow-motion", "insufficient-motion-depth") for f in findings):
            project("missing-requested-motion", E,
                    "screen motion requested but missing tactile feedback or state/entrance motion",
                    "pair control feedback with a meaningful transition, then replay both with reduced motion")
    if not no_ui and require_scroll and not agg["motion_scroll"]:
        project("missing-scroll-motion", E,
                "user requested scroll animations (--require-scroll) but no scroll-driven or viewport-reveal primitives were found",
                "add scroll progress / sticky header morph (useScroll/useTransform or animation-timeline: scroll()) and viewport-triggered section/list reveals (whileInView / IntersectionObserver / ScrollTrigger) with prefers-reduced-motion")
    if not no_ui and agg["motion"] and not agg["reduced"] and not has_per_file_rm_warn:
        project("no-reduced-motion", W, "motion present but no reduced-motion handling",
                "add the global prefers-reduced-motion guard")
    if not no_ui and agg["interactive"] and not agg["focus"]:
        project("no-focus-style", W, "interactive elements but no focus styles found",
                "add a visible :focus-visible ring")
    if not no_ui and not agg["tokens"]:
        project("no-tokens", W, "no design tokens found (custom properties or theme)",
                "lock tokens before components: references/tokens.md")

    counts = {lvl: sum(1 for f in findings if f["level"] == lvl) for lvl in (E, W, I)}
    score = max(0, 100 - sum(WEIGHT[f["level"]] for f in findings))
    if as_json:
        print(json.dumps({"files": len(files) + len(text_files), "score": score, "counts": counts,
                          "findings": findings}, indent=2, ensure_ascii=True))
    else:
        order = {E: 0, W: 1, I: 2}
        for f in sorted(findings, key=lambda x: (order[x["level"]], x["file"], x["line"])):
            loc = f["file"] if not f["line"] else "%s:%d" % (f["file"], f["line"])
            print("%-5s %-18s %s" % (f["level"].upper(), f["rule"], loc))
            print("      %s%s" % (f["message"], ("  [" + f["sample"] + "]") if f["sample"] else ""))
            print("      -> %s" % f["fix"])
        print("\n%d files | %d errors, %d warnings, %d notes | score %d/100" % (
            len(files) + len(text_files), counts[E], counts[W], counts[I], score))
        if not findings:
            print("Nothing mechanical found. Now do the tests that need eyes: "
                  "squint, swap, greyscale, keyboard, narrow, states.")
        else:
            print("A clean scan is necessary, not sufficient. See references/tells.md.")
    return 1 if counts[E] or (strict and counts[W]) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
