#!/usr/bin/env python3
"""prose_scan - mechanical check for machine-averaged prose, Indonesian and English.

Usage:
  prose_scan.py <file-or-dir> [more paths]   scan prose and visible UI text
  prose_scan.py -                            read plain text or Markdown from stdin
  prose_scan.py <path> --lang id|en|auto     force the language rules (default auto: both)
  prose_scan.py <path> --json                machine-readable output
  prose_scan.py <path> --strict              warnings also fail (exit 1)
  prose_scan.py --self-test                  verify the rules against built-in samples

Reads .md .mdx .txt .srt .vtt .html .htm .jsx .tsx .vue .svelte .astro, plus the strings in
.ts .js .json files that hold wording (named or placed under copy, content, messages, strings,
locales, i18n, lang, translations). A .ts, .js, or .json file named directly is always read.
Exit code: 0 clean or warnings only, 1 errors found, 2 usage error or nothing to read.

What it is: a list of phrases and shapes that make text read as written by nobody.
What it is not: an AI detector. It gives no authorship probability, and a clean scan
does not prove a person wrote the text or that its facts are true.

Levels: an error is a stock phrase with no use in finished copy, or a habit repeated
often enough to shape the text. A single ordinary word such as "penting" is never flagged.

To keep a flagged line on purpose, put this on the same line or the line above:
  <!-- prose-scan: allow <rule-id> - reason -->
Text between <!-- maxilun-example:bad --> and <!-- /maxilun-example:bad --> is skipped.
"""
import html
import json
import os
import re
import sys

E, W = "error", "warn"
WEIGHT = {E: 8, W: 3}
MARKDOWN = (".md", ".mdx", ".txt", ".srt", ".vtt")
MARKUP = (".html", ".htm", ".jsx", ".tsx", ".vue", ".svelte", ".astro")
STRINGS = (".ts", ".js", ".mjs", ".json")
WORDING_PATH = re.compile(r"(?:^|[/\\._-])(?:copy|copywriting|contents?|messages?|strings|locales?|i18n|lang|translations?)(?=[/\\._-])", re.I)
SKIP_DIRS = {"node_modules", ".git", "dist", "build", ".next", "out", "vendor", "coverage",
             ".turbo", ".cache", "__pycache__"}


def _rx(p):
    return re.compile(p, re.I)


# (id, language, level, pattern, message, fix)
RULES = [
    # Openings that delay the first fact.
    ("stock-opener", "id", E,
     _rx(r"\bdi (?:era|zaman|dunia)(?: \w+){0,3} (?:yang )?(?:serba|semakin|kian|penuh)\b"
         r"|\bdi tengah (?:pesatnya|derasnya|gempuran|ketatnya)\b"
         r"|\bseiring (?:dengan )?(?:berkembangnya|perkembangan|kemajuan|pesatnya) (?:zaman|teknologi|dunia)"
         r"|\bdalam (?:lanskap|dunia) (?:digital|bisnis|teknologi)(?: \w+){0,2} (?:yang )?(?:terus|semakin|kian|serba)\b"
         r"|\b(?:pernahkah|apakah) (?:anda|kamu) (?:pernah )?(?:merasa|bertanya-tanya|membayangkan)\b"),
     "stock opening", "delete it and start at the first fact"),
    ("stock-opener", "en", E,
     _rx(r"\bin (?:today|this)['’]?s? (?:\w+[- ]){0,4}(?:world|landscape|era|age|environment)\b"
         r"|\bin an (?:era|age|world) (?:of|where)\b"
         r"|\bin the ever[- ](?:evolving|changing)\b"
         r"|\bhave you ever (?:wondered|felt|found yourself)\b"
         r"|\bas (?:technology|the world|businesses) continues? to evolve\b"),
     "stock opening", "delete it and start at the first fact"),
    # Talking about the text instead of the subject.
    ("signpost", "id", E,
     _rx(r"\b(?:penting|perlu|patut|menarik) (?:untuk )?(?:dicatat|diingat|diketahui|digarisbawahi) bahwa\b"
         r"|\bmari (?:kita )?(?:selami|jelajahi|bahas|kupas|telusuri|simak)\b"
         r"|\b(?:dalam|pada) artikel ini,? (?:kita|kami|saya|anda) (?:akan|bisa)\b"
         r"|\btanpa berlama-lama\b|\btidak dapat dipungkiri\b|\btak bisa dipungkiri\b"),
     "announces a point instead of making it", "delete the lead-in and state the point"),
    ("signpost", "en", E,
     _rx(r"\bit(?:['’]s| is) (?:worth|important) (?:noting|to note|mentioning|to remember)\b"
         r"|\blet['’]s (?:dive|delve|explore|unpack|break (?:it|this) down)\b"
         r"|\bin this (?:article|post|guide),? (?:we|you)['’]?(?:ll| will)\b"
         r"|\bwithout further ado\b|\bhere['’]s the (?:thing|truth|kicker)\b|\blook no further\b"),
     "announces a point instead of making it", "delete the lead-in and state the point"),
    # Closings that repeat or cheer.
    ("stock-closer", "id", E,
     _rx(r"\btunggu apa lagi\b|\bjangan (?:ragu|sungkan) untuk (?:meng)?hubung\w*"
         r"|\bsemoga (?:artikel|tulisan|informasi|panduan) ini (?:bermanfaat|membantu)\b"
         r"|\bsiap (?:membawa|mengubah) \w+ (?:anda|kamu) ke (?:level|tingkat)\b"
         r"|(?:^|[.!?]\s+)(?:kesimpulannya|sebagai kesimpulan|pada akhirnya|singkatnya|dengan demikian),"),
     "stock closing", "end on the last fact or on the next concrete step"),
    ("stock-closer", "en", E,
     _rx(r"(?:^|[.!?]\s+)(?:in conclusion|in summary|ultimately|overall|to sum up|at the end of the day),"
         r"|\bthe possibilities are endless\b|\bthe future (?:is|looks) bright\b"
         r"|\bfeel free to (?:reach out|contact)\b|\bready to (?:take|transform|elevate|unlock)\b[^.?!]*\?"
         r"|\bi hope this (?:helps|email finds you)\b"),
     "stock closing", "end on the last fact or on the next concrete step"),
    # Chat residue pasted into a deliverable.
    ("assistant-residue", "id", E,
     _rx(r"\b(?:tentu(?: saja)?|baik)[,!] (?:berikut|ini(?:lah)?|saya akan)\b|\bsebagai (?:model|asisten) (?:bahasa|ai)\b"
         r"|\bapakah (?:anda|kamu) ingin saya\b"),
     "assistant reply left in the deliverable", "remove the sentence"),
    ("assistant-residue", "en", E,
     _rx(r"\b(?:certainly|sure|of course|absolutely)[,!] here(?:['’]s| is| are)\b|\bas an ai (?:language )?(?:model|assistant)\b"
         r"|\bwould you like me to\b|\bgreat question\b|\bi hope this meets\b"),
     "assistant reply left in the deliverable", "remove the sentence"),
    # A rejected idea set up only to be knocked down.
    ("false-contrast", "id", W,
     _rx(r"\bbukan (?:lagi )?(?:sekadar|hanya|cuma|sebatas)\b[^.!?\n]{2,90}\b(?:melainkan|tetapi|tapi|namun)\b"
         r"|\b(?:bukan|tidak|tak) (?:hanya|cuma|sekadar)\b[^.!?\n]{2,90}\b(?:tetapi|tapi|melainkan|namun) juga\b"
         r"|\b(?:tak|tidak) hanya itu\b|\bini bukan (?:tentang|soal) [^.!?\n]{2,60}[,.;] (?:ini|tapi|melainkan)\b"),
     "'not just X but Y' contrast", "say Y directly; keep X only if a reader really believes it"),
    ("false-contrast", "en", W,
     _rx(r"\b(?:it|this|that)(?:['’]s| is) not (?:just|only|merely|about)\b[^.!?\n]{2,80}(?:[;,.—–-]|\bbut\b)\s*(?:it|this|that|but)\b"
         r"|\b(?:is|are)(?:n['’]t| not) (?:just|only|merely) [^.!?\n]{2,80}[;,—–] ?(?:it|they|but)\b"
         r"|\bnot (?:just|only|merely) [^.!?\n]{2,80}\bbut(?: also)?\b"
         r"|\bmore than (?:just )?an? [^.!?\n]{2,40}[—–;,] "),
     "'not just X but Y' contrast", "say Y directly; keep X only if a reader really believes it"),
    # Claims with no content.
    ("hype", "id", E,
     _rx(r"\bmembuka (?:potensi|peluang tanpa batas)\b|\bpotensi penuh\b|\bsolusi (?:mutakhir|terdepan|terbaik|inovatif|all[- ]in[- ]one|komprehensif|menyeluruh)\b"
         r"|\bke (?:level|tingkat) (?:berikutnya|selanjutnya|yang lebih tinggi)\b|\bpengubah permainan\b"
         r"|\brevolusioner\b|\bmerevolusi\b|\bkelas dunia\b|\btanpa batas(?=\s*(?:[.,;!?]|$))|\bpengalaman (?:yang )?(?:mulus|tak terlupakan|luar biasa)\b"
         r"|\b(?:mem)?berdayakan bisnis\b|\btingkatkan (?:produktivitas|pengalaman)\b|\bmerajut\b|\bparadigma baru\b"),
     "promotional phrase with no fact in it", "name what the product does, for whom, with a number you can source"),
    ("hype", "en", E,
     _rx(r"\bunlock(?:ing|s)? (?:the|your|new|growth|value|\w+ potential)\b|\bseamless(?:ly)?\b|\bsupercharg\w+|\bgame[- ]chang\w+"
         r"|\bcutting[- ]edge\b|\bstate[- ]of[- ]the[- ]art\b|\brevolutioni[sz]\w+|\bnext[- ]level\b|\bbest[- ]in[- ]class\b"
         r"|\bworld[- ]class\b|\beffortless(?:ly)?\b|\btake (?:your|\w+) [^.!?\n]{2,30} to the next level\b|\bparadigm shift\b"
         r"|\bempower(?:s|ing)? (?:you|your|teams|businesses|users)\b"),
     "promotional phrase with no fact in it", "name what the product does, for whom, with a number you can source"),
    ("inflated-role", "id", W,
     _rx(r"\b(?:memainkan|memegang) peran(?:an)? (?:yang )?(?:sangat )?(?:penting|krusial|vital|kunci)\b"
         r"|\bmenjadi (?:kunci|fondasi|tonggak) (?:utama|penting|keberhasilan|kesuksesan)\b|\bbukti nyata\b"
         r"|\bdi garis depan\b"),
     "importance asserted, not shown", "state the effect it had"),
    ("inflated-role", "en", W,
     _rx(r"\bplays? an? (?:\w+ )?(?:pivotal|crucial|vital|key|significant) role\b|\b(?:stands?|serves?) as a testament\b"
         r"|\ba testament to\b|\brich tapestry\b|\bat the forefront of\b|\bunderscores? the (?:importance|need)\b"),
     "importance asserted, not shown", "state the effect it had"),
    ("ai-vocabulary", "en", W,
     _rx(r"\b(?:delv(?:e|es|ing)|tapestry|multifaceted|meticulous(?:ly)?|bolster(?:s|ed|ing)?|garner(?:s|ed|ing)?|"
         r"spearhead(?:s|ed|ing)?|holistic(?:ally)?|synergy|synergies|leverag(?:e|es|ing)|utili[sz](?:e|es|ing)|foster(?:s|ing)|"
         r"ever-evolving|transformative|groundbreaking|unprecedented|thought leader\w*)\b"),
     "overused model vocabulary", "use the plain word"),
    ("ai-vocabulary", "id", W,
     _rx(r"\b(?:sinergi(?:s|tas)?|holistik|transformatif|komprehensif|menyelami|selami lebih dalam|berkelanjutan dan inklusif|"
         r"ekosistem yang (?:dinamis|terintegrasi)|terintegrasi secara mulus|optimalisasi)\b"),
     "overused model vocabulary", "use the plain word"),
    # Translated English and passive officialese in product text.
    ("calque", "id", W,
     _rx(r"\bterjadi kesalahan yang tidak terduga\b|\bsesuatu (?:telah )?(?:berjalan|yang) salah\b|\bsilakan klik di sini\b"
         r"|\bpada akhir hari\b|\bmembuat perbedaan\b|\bkami di sini untuk (?:membantu|anda)\b"
         r"|\bdapat dilakukan (?:secara|dengan) (?:otomatis|mudah)\b|\badalah merupakan\b"),
     "translated or bureaucratic Indonesian", "say it the way a person at the counter would"),
    ("vague-error", "en", W, _rx(r"\boops\b|\bsomething went wrong\b|\ban unexpected error (?:has )?occurred\b"),
     "error text that helps nobody", "what failed, why, and what to do next"),
    ("vague-error", "id", W, _rx(r"\bups[,!]|\bterjadi kesalahan[.!](?:\s|$)"),
     "error text that helps nobody", "what failed, why, and what to do next"),
    # Dashboard theatre: status lines nobody measured.
    ("status-theatre", "*", E,
     _rx(r"\b(?:systems?|semua sistem|all systems) (?:nominal|normal|operational)(?=\s*(?:[.!]|$))|\b\d+(?:\.\d+)?% (?:nominal|verified|terverifikasi)\b"
         r"|\bcontrol plane\.|\b(?:alpha|beta|gamma) (?:entity|operational entity|processing node)\b"),
     "status or sample data that nothing produces", "show a measured value, or remove it"),
    ("unsourced-number", "*", W,
     _rx(r"\b99[.,]9+ ?%|\b(?:10|50|100|500)[.,]?000 ?\+ |\b\d{1,3}[kK]\+ (?:users|teams|customers|pengguna|pelanggan|tim)\b"
         r"|\bdipercaya (?:oleh )?(?:ribuan|jutaan|ratusan)\b|\btrusted by (?:thousands|millions|hundreds|leading|\d)"),
     "headline number or trust claim with no source", "cite the source in the brief, or delete the claim"),
]

LINKERS = {
    "id": _rx(r"(?:^|(?<=[.!?] ))(?:selain itu|lebih lanjut|lebih jauh lagi|di sisi lain|oleh karena itu|dengan demikian|"
              r"tak hanya itu|tidak hanya itu|menariknya|yang terpenting|namun demikian),"),
    "en": _rx(r"(?:^|(?<=[.!?] ))(?:moreover|furthermore|additionally|notably|importantly|interestingly|significantly|"
              r"consequently|indeed|undoubtedly|that said),"),
}
TRIAD = {
    "id": _rx(r"\b[\w-]+, [\w-]+,? (?:dan|serta) [\w-]+\b"),
    "en": _rx(r"\b[\w-]+, [\w-]+,? and [\w-]+\b"),
}
BOLD_BULLET = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s+(?:\*\*|__)[^*_\n]{2,60}(?:\*\*|__)\s*(?:[:：—–-]|\s[—–-]\s)|"
                         r"^\s*(?:[-*+]|\d+[.)])\s+(?:\*\*|__)[^*_\n]{2,60}[:：](?:\*\*|__)")
EMOJI = re.compile("[\U0001F300-\U0001FAFF\U00002600-\U000027BF\U0001F000-\U0001F2FF\U00002B50]")
ID_WORDS = set("yang dan di ke dari untuk dengan pada adalah ini itu tidak akan bisa kami anda kamu atau juga sudah "
               "karena saat dalam oleh lebih bagi agar jadi belum masih tanpa".split())
EN_WORDS = set("the and of to in for with is are that this it on as your you we our be can or not from by at an".split())
ALLOW = re.compile(r"prose-scan:\s*allow\s+([\w*-]+)(?:\s*-\s*|\s+)(\S.*)?")


def detect_lang(text):
    words = re.findall(r"[a-z]+", text.lower())
    i = sum(w in ID_WORDS for w in words)
    e = sum(w in EN_WORDS for w in words)
    if not i and not e:
        return {"id", "en"}
    if min(i, e) * 3 >= max(i, e):
        return {"id", "en"}
    return {"id"} if i > e else {"en"}


def _blank(m):
    """Replace a match with its newlines so later line numbers stay true."""
    return "\n" * m.group(0).count("\n")


def _drop_bad_examples(text):
    return re.sub(r"<!--\s*maxilun-example:bad\s*-->[\s\S]*?<!--\s*/maxilun-example:bad\s*-->", _blank, text)


def _allowed(text):
    allowed = {}
    for n, line in enumerate(text.split("\n"), 1):
        m = ALLOW.search(line)
        # A reason is required: an allow comment with none is ignored.
        if m and re.sub(r"[-\s*/}>]+", "", m.group(2) or ""):
            for k in (n, n + 1):
                allowed.setdefault(k, set()).add(m.group(1))
    return allowed


def markdown_lines(text):
    """[(line number, prose)] with front matter, code, links, and comments removed."""
    text = re.sub(r"\A---\n[\s\S]*?\n---[ \t]*(?=\n|\Z)", _blank, text)
    text = re.sub(r"^([ \t]*)(```+|~~~+)[^\n]*\n[\s\S]*?(?:^[ \t]*\2[ \t]*$|\Z)", _blank, text, flags=re.M)
    text = re.sub(r"<!--[\s\S]*?-->", _blank, text)
    text = re.sub(r"<(script|style|svg|pre|code)\b[\s\S]*?</\1>", _blank, text, flags=re.I)
    out = []
    for n, line in enumerate(text.split("\n"), 1):
        line = re.sub(r"`[^`\n]*`", "x", line)
        line = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", line)
        line = re.sub(r"</?[a-zA-Z][^>]*>", " ", line)
        out.append((n, line))
    return out


TEXT_ATTR = re.compile(r"\b(?:title|placeholder|aria-label|alt|label|heading|sub(?:title|heading)?|description|desc|content|"
                       r"message|text|tagline|headline|caption|cta\w*|h1|h2|copy|body|error|empty)"
                       r"\s*[=:]\s*\{?\s*(\"[^\"\n]{3,}\"|'[^'\n]{3,}'|`[^`]{3,}`)", re.I)


def markup_lines(text, is_html):
    """[(line number, visible text)] from HTML or component source."""
    text = re.sub(r"<!--[\s\S]*?-->|\{/\*[\s\S]*?\*/\}|/\*[\s\S]*?\*/", _blank, text)
    text = re.sub(r"<style\b[\s\S]*?</style>", _blank, text, flags=re.I)
    attrs = text
    text = re.sub(r"<(script|pre|code|svg)\b[\s\S]*?</\1>" if is_html else r"<(pre|code|svg)\b[\s\S]*?</\1>",
                  _blank, text, flags=re.I)
    # Inline tags sit inside a sentence; join them so a phrase is not cut in half.
    joined = re.sub(r"</?(?:b|i|em|strong|a|span|mark|small|u)\b[^<>]*>", " ", text, flags=re.I) if is_html else text
    out = []
    for m in re.finditer(r">([^<>]+)<", joined):
        raw = m.group(1)
        if not is_html:
            raw = re.sub(r"\{[^{}]*\}", " ", raw)
            if re.search(r"=>|[;{}]|\b(?:const|return|function|import|export)\b|&&|\|\|", raw):
                continue
        body = re.sub(r"\s+", " ", html.unescape(raw)).strip()
        if re.search(r"[^\W\d_]{2,}", body):
            lead = len(raw) - len(raw.lstrip())
            out.append((joined[:m.start(1) + lead].count("\n") + 1, body))
    for m in TEXT_ATTR.finditer(attrs):
        out.append((attrs[:m.start(1)].count("\n") + 1, html.unescape(m.group(1)[1:-1])))
    return sorted(set(out))


def string_lines(text):
    """[(line number, string)] for quoted text of two words or more in .ts, .js, and .json."""
    out = []
    for m in re.finditer(r"\"((?:[^\"\\\n]|\\.)+)\"|'((?:[^'\\\n]|\\.)+)'|`((?:[^`\\]|\\.)+)`", text):
        body = re.sub(r"\$\{[^}]*\}|\{\{?[^}]*\}?\}", " x ", next(g for g in m.groups() if g))
        body = re.sub(r"\\(.)", lambda e: " " if e.group(1) in "nt" else e.group(1), body)
        if re.search(r"[^\W\d_]{2,}\W+[^\W\d_]{2,}", body):
            out.append((text[:m.start()].count("\n") + 1, re.sub(r"\s+", " ", body).strip()))
    return out


def is_wording_file(path):
    return path.lower().endswith(STRINGS) and bool(WORDING_PATH.search(path))


def _sentences(lines):
    body = [re.sub(r"^\s*(?:[-*+]|\d+[.)])\s+|[*_]{1,3}", "", t).strip() for _, t in lines
            if t.strip() and not re.match(r"\s*(?:#|\||>|[-*+]\s|\d+[.)]\s)", t)]
    return [s for s in re.split(r"(?<=[.!?])\s+", " ".join(body)) if len(s.split()) >= 3]


def scan_text(text, path="<text>", lang="auto"):
    """Return a list of findings for one document."""
    text = text.replace("\r\n", "\n")
    ext = os.path.splitext(path)[1].lower()
    allowed = _allowed(text)
    text = _drop_bad_examples(text)
    is_markup = ext in MARKUP + STRINGS
    if ext in STRINGS:
        lines = string_lines(text)
    elif is_markup:
        lines = markup_lines(text, ext in (".html", ".htm"))
    else:
        lines = markdown_lines(text)
    langs = detect_lang(" ".join(t for _, t in lines)) if lang == "auto" else {lang}
    findings = []

    def add(rule, level, line, msg, fix, sample=""):
        ok = allowed.get(line, ())
        if rule in ok or "*" in ok:
            return
        findings.append({"file": path, "line": line, "rule": rule, "level": level, "message": msg,
                         "fix": fix, "sample": re.sub(r"\s+", " ", sample).strip()[:90]})

    # Markdown wraps sentences over lines, so match on paragraphs and map back to lines.
    blocks = []
    if is_markup:
        blocks = [(t, [(0, n)]) for n, t in lines]
    else:
        cur, starts = "", []
        for n, t in lines + [(0, "")]:
            boundary = not t.strip() or re.match(r"\s*(?:#|\||>|[-*+]\s|\d+[.)]\s)", t)
            if boundary and cur:
                blocks.append((cur, starts))
                cur, starts = "", []
            if t.strip():
                clean = re.sub(r"\*\*|__", "", t.strip())
                clean = re.sub(r"^(?:#+|>|[-*+]|\d+[.)])\s+", "", clean)
                cur += " " if cur else ""
                starts.append((len(cur), n))
                cur += clean

    for body, starts in blocks:
        for rule, rl, level, rx, msg, fix in RULES:
            if rl != "*" and rl not in langs:
                continue
            for m in rx.finditer(body):
                line = [n for off, n in starts if off <= m.start()][-1]
                add(rule, level, line, msg, fix, m.group(0))

    # One contrast is a choice, three are a habit.
    contrast = [f for f in findings if f["rule"] == "false-contrast"]
    if len(contrast) >= 3:
        for f in contrast:
            f["level"] = E

    prose = " ".join(b for b, _ in blocks)
    words = len(re.findall(r"\w+", prose))
    first = lines[0][0] if lines else 1

    links = [m for lg in langs for b, _ in blocks for m in LINKERS[lg].finditer(b)]
    if len(links) >= 3 and len(links) * 120 >= words:
        add("linker-chain", E if len(links) >= 5 else W, first,
            "%d sentences open with a formal connector" % len(links),
            "cut the connectors; order the facts so they follow on their own", links[0].group(0))
    dashes = len(re.findall(r"\w ?— ?\w", prose))
    if dashes >= 3 and dashes * 150 >= words:
        add("dash-habit", W, first, "%d em dashes in %d words" % (dashes, words),
            "use a full stop, comma, or brackets for most of them")
    if not is_markup:
        run, start = 0, 0
        for n, t in lines + [(0, "x")]:
            if BOLD_BULLET.search(t):
                start = start or n
                run += 1
            elif t.strip():
                if run >= 3:
                    add("bold-label-list", W, start, "%d list items in a row shaped 'bold label: explanation'" % run,
                        "write it as sentences, or as a table if readers will compare the items")
                run, start = 0, 0
        marks = [n for n, t in lines if re.match(r"\s*(?:#+|[-*+]|\d+[.)])?\s*(?:\*\*)?\s*", t)
                 and EMOJI.match(re.sub(r"^\s*(?:#+|[-*+]|\d+[.)])?\s*(?:\*\*)?\s*", "", t))]
        if marks:
            add("emoji-marker", E if len(marks) >= 3 else W, marks[0],
                "%d headings or list items start with an emoji" % len(marks), "remove them; the words carry the meaning")
        triads = sum(len(TRIAD[lg].findall(prose)) for lg in langs)
        if triads >= 4 and triads * 60 >= words:
            add("triad-habit", W, first, "%d three-item lists in %d words" % (triads, words),
                "keep the items that matter; two or four are allowed")
        sents = _sentences(lines)
        if len(sents) >= 10:
            size = [len(s.split()) for s in sents]
            mean = sum(size) / len(size)
            spread = (sum((x - mean) ** 2 for x in size) / len(size)) ** 0.5 / mean
            if spread < 0.25:
                add("flat-rhythm", W, first, "%d sentences of nearly equal length (about %d words each)" % (len(size), round(mean)),
                    "join two related facts, and let a short sentence stand alone")
        # A number, a name mid-sentence, or an identifier ties a text to one subject.
        if words >= 120:
            anchors = len(re.findall(r"\d", prose)) + len(re.findall(r"(?<=[a-z,] )[A-Z][\w-]+", prose)) + prose.count(" x")
            if anchors == 0:
                add("no-anchor", W, first, "%d words with no number, name, or identifier" % words,
                    "add the fact that makes this text about one subject, or cut it")
    findings.sort(key=lambda f: (f["line"], f["rule"]))
    return findings


def collect(paths):
    files = []
    for p in paths:
        if os.path.isfile(p):
            files.append(p)
        elif os.path.isdir(p):
            for root, dirs, names in os.walk(p):
                dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
                rel = os.path.relpath(root, p)
                files += [os.path.join(root, n) for n in names if n.lower().endswith(MARKDOWN + MARKUP)
                          or is_wording_file(os.path.join(rel, n))]
        else:
            print("not found: %s" % p, file=sys.stderr)
    return sorted(set(files))


def self_test():
    bad = [
        ("id", "stock-opener", "Di era digital yang serba cepat ini, toko perlu berubah."),
        ("id", "signpost", "Penting untuk dicatat bahwa stok berubah."),
        ("id", "false-contrast", "Ini bukan sekadar aplikasi, melainkan sebuah gerakan."),
        ("id", "stock-closer", "Jadi, tunggu apa lagi?"),
        ("id", "assistant-residue", "Tentu, berikut draf artikelnya."),
        ("en", "stock-opener", "In today's fast-paced world, teams struggle."),
        ("en", "false-contrast", "It's not just a tool; it's a movement."),
        ("en", "hype", "Unlock your potential."),
        ("en", "assistant-residue", "Certainly! Here is the draft."),
        ("en", "status-theatre", "System nominal"),
    ]
    good = [
        ("id", "Cabang Cicalengka kehabisan beras 5 kg sejak Selasa. Pak Dedi sudah memesan 40 karung."),
        ("id", "Penting: bawa KTP asli. Loket tutup pukul 15.00."),
        ("id", "Dia bukan guru, tapi petugas perpustakaan."),
        ("en", "The importer stopped at row 14 because the price column uses commas."),
        ("en", "Bring the original receipt. The desk closes at 3 pm."),
    ]
    failed = []
    for lg, rule, s in bad:
        if rule not in {f["rule"] for f in scan_text(s, "x.md", lg)}:
            failed.append("missed %s: %s" % (rule, s))
    for lg, s in good:
        got = [f["rule"] for f in scan_text(s, "x.md", lg)]
        if got:
            failed.append("false alarm %s: %s" % (got, s))
    if not scan_text("<p>Kami siap\n <b>membuka</b> potensi Anda</p>", "x.html", "id"):
        failed.append("missed a phrase split by an inline tag")
    if scan_text("```\nIn today's fast-paced world\n```", "x.md", "en"):
        failed.append("scanned a code block")
    if scan_text("<!-- prose-scan: allow hype - client slogan -->\nUnlock your potential.", "x.md", "en"):
        failed.append("ignored an allow comment that has a reason")
    if not scan_text("<!-- prose-scan: allow hype -->\nUnlock your potential.", "x.md", "en"):
        failed.append("accepted an allow comment without a reason")
    if not scan_text('{"hero": "Unlock your potential"}', "locales/en.json", "en"):
        failed.append("missed a phrase in a locale file")
    for f in failed:
        print("FAIL " + f)
    print("prose_scan self-test: %d checks, %d failed" % (len(bad) + len(good) + 5, len(failed)))
    return 1 if failed else 0


def main(argv):
    for s in (sys.stdout, sys.stderr):
        if hasattr(s, "reconfigure"):
            s.reconfigure(encoding="utf-8", errors="replace")
    if "--self-test" in argv:
        return self_test()
    lang, paths, i = "auto", [], 0
    while i < len(argv):
        a = argv[i]
        if a == "--lang" or a.startswith("--lang="):
            lang = a.split("=", 1)[1] if "=" in a else (argv[i + 1] if i + 1 < len(argv) else "")
            i += "=" not in a
        elif a == "-" or not a.startswith("--"):
            paths.append(a)
        elif a not in ("--json", "--strict"):
            print("unknown option: %s\n%s" % (a, __doc__), file=sys.stderr)
            return 2
        i += 1
    if lang not in ("auto", "id", "en") or not paths:
        print(__doc__)
        return 2
    findings, count = [], 0
    if "-" in paths:
        if hasattr(sys.stdin, "reconfigure"):
            sys.stdin.reconfigure(encoding="utf-8", errors="replace")
        findings += scan_text(sys.stdin.read(), "<stdin>", lang)
        count = 1
    for f in collect([p for p in paths if p != "-"]):
        with open(f, encoding="utf-8", errors="replace") as fh:
            findings += scan_text(fh.read(), f, lang)
        count += 1
    if not count:
        print("no prose files found")
        return 2
    n = {lv: sum(f["level"] == lv for f in findings) for lv in (E, W)}
    if "--json" in argv:
        print(json.dumps({"files": count, "counts": n, "findings": findings}, indent=2, ensure_ascii=True))
    else:
        for f in sorted(findings, key=lambda x: (x["level"] != E, x["file"], x["line"])):
            print("%-5s %-18s %s:%d" % (f["level"].upper(), f["rule"], f["file"], f["line"]))
            print("      %s%s" % (f["message"], "  [%s]" % f["sample"] if f["sample"] else ""))
            print("      -> %s" % f["fix"])
        print("\n%d files | %d errors, %d warnings" % (count, n[E], n[W]))
        print("This checks phrasing and shape only. Read the text aloud, check every fact against its source, "
              "and run the swap test before delivery.")
    return 1 if n[E] or ("--strict" in argv and n[W]) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
