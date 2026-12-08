#!/usr/bin/env python3
"""Divergence generator: pick design directions that do not repeat each other.

  python scripts/direction.py --domain "koperasi petani kopi" --seed "Koperasi Tani Makmur" [--n 3]
                              [--history PATH] [--json]
  python scripts/direction.py --record buku-kas --project "Koperasi Tani Makmur" [--history PATH]
  python scripts/direction.py --selftest

Scores scripts/directions.json by domain affinity, breaks ties with a seeded hash, drops directions
recorded in the last 5 history entries, and returns n candidates that differ pairwise in topology,
palette temperature, page ground and device; at most one candidate may be paper-warm. Stdlib only.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIRECTIONS_PATH = HERE / "directions.json"
DEVICES_PATH = HERE.parent / "references" / "visual-devices.md"
BY_PROBLEM_PATH = HERE.parent / "references" / "design-md" / "by-problem.md"
DEFAULT_HISTORY = Path(".maxilun") / "design-history.json"
WINDOW = 5
TEMPERATURES = ("warm", "cool", "neutral", "duo")
MAX_N = len(TEMPERATURES)
GROUNDS = ("white-clinical", "paper-warm", "tinted-light", "mid-tone", "dark-ink", "saturated-field")
MAX_PER_GROUND = 10  # matches directions.json notes: no ground on more than 10 directions
MAX_PAPER_WARM = 4
REQUIRED = ("id", "name", "topology", "ground", "type", "palette", "devices", "imagery", "motion",
            "density", "domain_affinity", "not_with")


# ---------------------------------------------------------------- data

def load_directions(path: Path = DIRECTIONS_PATH) -> list[dict]:
    return json.loads(path.read_text(encoding="utf-8"))["directions"]


def parse_devices(path: Path = DEVICES_PATH) -> tuple[set[str], dict[str, set[str]]]:
    """Return (device ids, never-with map) parsed from visual-devices.md."""
    ids: set[str] = set()
    never: dict[str, set[str]] = {}
    current = None
    for line in path.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^### `([a-z0-9-]+)`\s*$", line)
        if m:
            current = m.group(1)
            ids.add(current)
            never[current] = set()
            continue
        if line.startswith("## "):
            current = None
        if current and line.startswith("- **Never with:**"):
            never[current] = set(re.findall(r"`([a-z0-9-]+)`", line.split(":**", 1)[1]))
    return ids, never


def validate(directions: list[dict], device_ids: set[str], never: dict[str, set[str]]) -> list[str]:
    errs: list[str] = []
    ids = [d.get("id") for d in directions]
    if len(set(ids)) != len(ids):
        errs.append("duplicate direction ids")
    known = set(ids)
    for d in directions:
        i = d.get("id", "?")
        for k in REQUIRED:
            if k not in d:
                errs.append(f"{i}: missing field {k}")
        if errs and any(e.startswith(f"{i}: missing") for e in errs):
            continue
        if d["ground"] not in GROUNDS:
            errs.append(f"{i}: bad ground {d['ground']!r}")
        if d["palette"].get("temperature") not in TEMPERATURES:
            errs.append(f"{i}: bad palette temperature")
        for k in ("system", "network"):
            if k not in d["type"]:
                errs.append(f"{i}: type.{k} missing")
        if not d["devices"]:
            errs.append(f"{i}: no devices")
        for dev in d["devices"]:
            if dev not in device_ids:
                errs.append(f"{i}: unknown device {dev}")
        for a in d["devices"]:
            for b in d["devices"]:
                if a != b and b in never.get(a, set()):
                    errs.append(f"{i}: devices {a} and {b} are never-with")
        for o in d["not_with"]:
            if o not in known:
                errs.append(f"{i}: not_with unknown direction {o}")
            if o == i:
                errs.append(f"{i}: not_with itself")
        if not d["domain_affinity"]:
            errs.append(f"{i}: empty domain_affinity")
    return errs + _ground_budget_errors(directions)


def _ground_budget_errors(directions: list[dict]) -> list[str]:
    """Corpus-level cap so no single ground dominates the generated designs."""
    counts = {g: sum(1 for d in directions if d.get("ground") == g) for g in GROUNDS}
    errs = [f"ground {g} used by {c} directions (max {MAX_PER_GROUND})" for g, c in counts.items() if c > MAX_PER_GROUND]
    if counts["paper-warm"] > MAX_PAPER_WARM:
        errs.append(f"paper-warm used by {counts['paper-warm']} directions (max {MAX_PAPER_WARM})")
    return errs


# ---------------------------------------------------------------- history

def load_history(path: Path) -> list[dict]:
    if not path.exists():
        return []
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return []
    entries = data.get("entries", []) if isinstance(data, dict) else []
    return [e for e in entries if isinstance(e, dict) and e.get("direction")]


def recent_ids(entries: list[dict], window: int = WINDOW) -> list[str]:
    return [e["direction"] for e in entries[-window:]]


def record(path: Path, direction_id: str, project: str) -> dict:
    entries = load_history(path)
    entry = {"direction": direction_id, "project": project,
             "at": datetime.now(timezone.utc).isoformat(timespec="seconds")}
    entries.append(entry)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps({"entries": entries}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    tmp.replace(path)
    return entry


# ---------------------------------------------------------------- scoring

def _norm(text: str) -> str:
    return re.sub(r"\s+", " ", text.lower().strip())


# directions.json keywords are mostly Indonesian; English briefs would otherwise all score zero.
ALIASES = {
    "attendance": "absensi", "rollcall": "absensi", "roll": "absensi", "student": "siswa sekolah",
    "students": "siswa sekolah", "teacher": "guru", "classroom": "kelas sekolah", "exam": "ujian",
    "cooperative": "koperasi simpan pinjam", "coop": "koperasi", "savings": "tabungan simpan pinjam",
    "loan": "pinjaman simpan pinjam", "treasurer": "bendahara kas", "accounting": "akuntansi pembukuan",
    "coffee": "kopi kedai kopi", "cafe": "kafe kedai", "restaurant": "restoran kuliner", "menu": "menu makanan",
    "pos": "kasir toko", "cashier": "kasir", "retail": "toko", "store": "toko", "shop": "toko",
    "clinic": "klinik kesehatan", "hospital": "rumah sakit kesehatan", "patient": "pasien", "doctor": "dokter",
    "pharmacy": "apotek farmasi", "queue": "antrian loket", "village": "desa", "farm": "petani pertanian",
    "farmer": "petani", "harvest": "panen", "ticket": "tiket acara", "concert": "konser musik",
    "music": "musik", "payment": "pembayaran", "bank": "bank keuangan", "delivery": "pengiriman logistik",
    "warehouse": "gudang stok", "inventory": "stok gudang", "library": "perpustakaan", "church": "paroki",
    "mosque": "masjid", "government": "pemerintah layanan publik", "municipal": "kelurahan pemerintah",
    "news": "berita", "magazine": "majalah", "course": "kursus belajar", "learning": "belajar kelas",
    "kids": "anak", "hotel": "hotel penginapan", "travel": "perjalanan wisata", "tourism": "pariwisata wisata",
    "fashion": "fashion", "gym": "gym kebugaran", "wedding": "pernikahan undangan", "photographer": "fotografer foto",
    "parking": "parkir", "transport": "transport armada", "logistics": "logistik pengiriman",
    "invoice": "invoice keuangan", "tax": "pajak", "form": "formulir", "booking": "reservasi booking",
    "reservation": "reservasi", "analytics": "analitik dashboard", "admin": "panel admin dashboard",
    "game": "game gaming", "crypto": "kripto crypto", "editor": "editor editing", "video": "video editor video",
}


def expand_domain(domain: str) -> str:
    """Append Indonesian equivalents of English domain words so keyword matching sees both."""
    tokens = re.findall(r"[a-z0-9&]+", _norm(domain))
    extra = [ALIASES[t] for t in tokens if t in ALIASES]
    return _norm(domain + " " + " ".join(extra)) if extra else _norm(domain)


def affinity(direction: dict, domain: str) -> float:
    """Keyword hits: phrase 3, whole word 2, substring (keyword of 4+ chars) 1. English words are aliased."""
    text = expand_domain(domain)
    tokens = set(re.findall(r"[a-z0-9&]+", text))
    score = 0.0
    for kw in direction["domain_affinity"]:
        kw = _norm(kw)
        if " " in kw:
            if kw in text:
                score += 3
        elif kw in tokens:
            score += 2
        elif len(kw) >= 4 and kw in text:
            score += 1
    return score


def tiebreak(seed: str, direction_id: str) -> int:
    return int(hashlib.sha256(f"{seed}|{direction_id}".encode("utf-8")).hexdigest()[:12], 16)


def rank(directions: list[dict], domain: str, seed: str, entries: list[dict]) -> list[tuple[float, dict]]:
    """Order by score (descending) with a mild penalty for repeating the latest project's look."""
    by_id = {d["id"]: d for d in directions}
    last = by_id.get(entries[-1]["direction"]) if entries else None
    scored = []
    for d in directions:
        s = affinity(d, domain)
        if last:
            if d["topology"] == last["topology"]:
                s -= 0.5
            if d["palette"]["temperature"] == last["palette"]["temperature"]:
                s -= 0.25
            if d["ground"] == last["ground"]:
                s -= 0.4
        scored.append((s, d))
    # A direction with no keyword match is a wildcard; among wildcards prefer ones that share the best-fitting
    # direction's register and density, so a utility screen is not paired with a neon showcase by hash luck.
    best = max(scored, key=lambda sd: sd[0], default=None)
    if best and best[0] > 0:
        lead = best[1]
        scored = [(s + (0.3 if d.get("register") == lead.get("register") else 0.0)
                     + (0.2 if d.get("density") == lead.get("density") else 0.0), d) if s <= 0 else (s, d)
                  for s, d in scored]
    scored.sort(key=lambda sd: (-sd[0], tiebreak(seed, sd[1]["id"])))
    return scored


def _differs(a: dict, b: dict, strict: bool) -> bool:
    if a["topology"] == b["topology"]:
        return False
    if a["palette"]["temperature"] == b["palette"]["temperature"]:
        return False
    if a["ground"] == b["ground"]:
        return False
    if a["devices"][0] == b["devices"][0]:
        return False
    if strict and set(a["devices"]) & set(b["devices"]):
        return False
    if b["id"] in a["not_with"] or a["id"] in b["not_with"]:
        return False
    return True


def choose(ranked: list[tuple[float, dict]], n: int) -> tuple[list[tuple[float, dict]], str]:
    """Best-ranked set of n that pairwise differ (topology, temperature, ground, primary device); strict = also no
    shared device at all. The top-ranked direction always leads; when the best-fitting directions all share one
    ground, the remaining slots are filled from other grounds, so a set never holds two of the same ground
    (hence never two paper-warm)."""
    for strict in (True, False):
        def dfs(start: int, picked: list[int]):
            if len(picked) == n:
                return picked
            for i in range(start, len(ranked)):
                if all(_differs(ranked[j][1], ranked[i][1], strict) for j in picked):
                    found = dfs(i + 1, picked + [i])
                    if found:
                        return found
            return None
        found = dfs(0, [])
        if found:
            return [ranked[i] for i in found], ("strict" if strict else "primary-device-only")
    return [], "none"


def pick(directions: list[dict], domain: str, seed: str, n: int, entries: list[dict]):
    excluded = set(recent_ids(entries))
    pool = [d for d in directions if d["id"] not in excluded]
    ranked = rank(pool, domain, seed, entries)
    chosen, mode = choose(ranked, n)
    return chosen, sorted(excluded), mode


# ---------------------------------------------------------------- design-md reference picks

# Problem group (prefix of the by-problem.md line) -> words in the domain text that select it.
PROBLEM_KEYWORDS = {
    "Dense data": ("dashboard", "admin", "tabel", "table", "operator", "analitik", "analytics", "monitoring", "laporan",
                   "report", "stok", "inventory", "absensi", "attendance", "kasir", "pos", "antrian", "queue", "gudang"),
    "Long reading": ("docs", "dokumentasi", "berita", "news", "blog", "artikel", "editorial", "majalah", "wiki", "panduan",
                     "knowledge", "perpustakaan", "library"),
    "Dark surfaces": ("terminal", "developer", "devtools", "gaming", "game", "kripto", "crypto", "trading", "streaming",
                      "malam", "console"),
    "Warm, friendly": ("komunitas", "community", "keluarga", "anak", "kids", "kuliner", "restoran", "kedai", "kopi", "cafe",
                       "wisata", "koperasi", "desa", "posyandu"),
    "Commerce": ("toko", "shop", "store", "marketplace", "e-commerce", "ecommerce", "booking", "reservasi", "hotel",
                 "pricing", "katalog", "belanja", "pasar"),
    "Finance": ("keuangan", "finance", "fintech", "bank", "pembayaran", "payment", "dompet", "wallet", "tabungan",
                "simpan", "pinjam", "investasi", "koperasi"),
    "Photography": ("foto", "photo", "fotografer", "portfolio", "portofolio", "otomotif", "properti", "fashion", "film",
                    "galeri", "wisata", "travel", "produk"),
    "Restraint": ("pemerintah", "layanan", "publik", "klinik", "kesehatan", "sekolah", "pendidikan", "dinas", "kelurahan"),
    "Forms": ("form", "formulir", "pendaftaran", "registrasi", "onboarding", "checkout", "ppdb", "pengajuan", "absensi"),
}


# Words in a brief's catalog line that confirm it really addresses the problem group (guards against file-list noise).
PROBLEM_CUES = {
    "Dense data": ("dense", "data", "table", "dashboard", "ledger", "console", "numbers", "operator", "metrics"),
    "Long reading": ("editorial", "reading", "docs", "documentation", "serif", "article", "newsroom"),
    "Dark surfaces": ("dark", "black", "night", "terminal", "neon"),
    "Warm, friendly": ("warm", "friendly", "soft", "rounded", "community", "cream"),
    "Commerce": ("marketplace", "booking", "pricing", "commerce", "checkout", "shop", "store"),
    "Finance": ("payment", "finance", "trust", "money", "trading", "fintech", "wallet"),
    "Photography": ("photography", "photo", "imagery", "full-bleed", "product"),
    "Restraint": ("restraint", "quiet", "calm", "single accent", "one accent", "monochrome", "plain"),
    "Forms": ("form", "step", "onboarding", "workflow", "input", "wizard"),
}


# A brief written for one audience is a poor structural reference for another: penalise unless the domain asks for it.
AUDIENCE_CUES = (
    (("developer", "database", "infrastructure", "terminal", "api ", "cloud", "devops"),
     ("developer", "devtools", "devops", "software", "saas", "api", "cloud", "database", "coding", "engineer")),
    (("luxury", "motorsport", "supercar", "automotive", "racing", "car "),
     ("otomotif", "automotive", "car", "mobil", "motor", "luxury", "premium", "fashion", "properti")),
    (("casino", "sportsbook", "betting"), ("casino", "game", "gaming", "esports", "arena", "sport")),
)


def audience_penalty(desc: str, tokens: set) -> int:
    """Number of audience cue groups the brief belongs to that the domain does not ask for."""
    return sum(1 for brief_cues, domain_cues in AUDIENCE_CUES
               if any(c in desc for c in brief_cues) and not any(d in tokens for d in domain_cues))


def parse_catalog(path: Path = BY_PROBLEM_PATH) -> dict[str, str]:
    """File name -> catalog description from by-problem.md."""
    out: dict[str, str] = {}
    if path.exists():
        for line in path.read_text(encoding="utf-8").splitlines():
            m = re.match(r"^- `([a-z0-9-]+\.md)`: (.+)$", line)
            if m:
                out[m.group(1)] = m.group(2).lower()
    return out


def parse_problem_groups(path: Path = BY_PROBLEM_PATH) -> dict[str, list[str]]:
    """Map problem-group key -> brief file names, read from design-md/by-problem.md. Empty when the file is absent."""
    groups: dict[str, list[str]] = {}
    if not path.exists():
        return groups
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.startswith("- **") or "`" not in line:
            continue
        title = line[4:].split("**", 1)[0]
        for key in PROBLEM_KEYWORDS:
            if title.startswith(key):
                groups[key] = re.findall(r"`([a-z0-9-]+\.md)`", line)
    return groups


def reference_picks(domain: str, seed: str, direction: dict, limit: int = 2) -> tuple[list[str], list[str]]:
    """Up to `limit` design-md briefs shared by the most matching problem groups, with the groups used.
    Briefs are structure references only; the Origin still comes from the domain's own objects."""
    groups = parse_problem_groups()
    if not groups:
        return [], []
    text = expand_domain(domain)
    tokens = set(re.findall(r"[a-z0-9&-]+", text))
    hits = [k for k, words in PROBLEM_KEYWORDS.items() if k in groups and any(w in tokens or (len(w) >= 5 and w in text) for w in words)]
    if not hits:  # no keyword: fall back on what the chosen direction itself says about density and register
        hits = ["Dense data"] if direction.get("density") == "dense" else ["Restraint"]
        if direction.get("register") == "showcase":
            hits = ["Photography"]
        hits = [h for h in hits if h in groups]
    votes: dict[str, int] = {}
    for k in hits:
        for f in groups[k]:
            votes[f] = votes.get(f, 0) + 1
    catalog = parse_catalog()

    def cue_hits(f: str) -> int:
        desc = catalog.get(f, "")
        return sum(1 for k in hits for w in PROBLEM_CUES.get(k, ()) if w in desc)

    ordered = sorted(votes, key=lambda f: (-(votes[f] * 2 + cue_hits(f) - 4 * audience_penalty(catalog.get(f, ""), tokens)),
                                           tiebreak(seed, f)))
    return ordered[:limit], hits


# ---------------------------------------------------------------- output

def fit_label(score: float) -> str:
    if score >= 4:
        return "high"
    if score >= 1:
        return "medium"
    return "none (wildcard)"


def _cell(text: str) -> str:
    return str(text).replace("|", "/").replace("\n", " ")


def render_table(chosen, excluded, domain, seed, mode, n, motion_requested: bool = False) -> str:
    head = ("| # | Direction | Topology | Ground | Palette | Devices | Type: system / network | Imagery | Motion | Density | Fit |\n"
            "|---|---|---|---|---|---|---|---|---|---|---|")
    rows = []
    for k, (score, d) in enumerate(chosen, 1):
        net = d["type"]["network"]
        pair = " + ".join(x for x in (net.get("display"), net.get("text"), net.get("mono")) if x)
        rows.append("| " + " | ".join(_cell(c) for c in (
            k,
            f"`{d['id']}` {d['name']}",
            d["topology"],
            d["ground"],
            f"{d['palette']['temperature']}: {d['palette']['recipe']}. Lightness: {d['palette']['lightness']}",
            ", ".join(d["devices"]) + " (primary: " + d["devices"][0] + ")",
            f"{d['type']['system']} / {pair} (web fonts only if the Brief's Delivery allows)",
            d["imagery"], d["motion"], d["density"], fit_label(score))) + " |")
    out = [f"Direction candidates for: {domain} (seed: {seed})", "", head, *rows, ""]
    if len(chosen) < n:
        out.append(f"WARNING: only {len(chosen)} of {n} candidates satisfy the divergence rules; "
                   "widen the history window or ask for fewer.")
    if mode == "primary-device-only":
        out.append("Note: candidates differ in primary device but share a supporting device.")
    if chosen:
        refs, groups = reference_picks(domain, seed, chosen[0][1])
        if refs:
            out.append("Reference briefs for the lead candidate (references/design-md/, structure only, open at most two): "
                       + ", ".join(f"`{r}`" for r in refs) + " from problem group(s): " + ", ".join(groups))
    out.append("Excluded by history (last %d): %s" % (WINDOW, ", ".join(excluded) if excluded else "none"))
    out.append("Pick one, write it into the Brief as Direction=<id> (topology, palette recipe, devices, type "
               "choice by Delivery), then run: direction.py --record <id> --project <name>.")
    out.append("Candidates are starting points: adapt to the Origin, and justify any change in DECISIONS.")
    if motion_requested:
        out.append("USER-REQUESTED MOTION PRECEDENCE ACTIVE: Load ../maxilun-motion/references/ui-motion-recipes.md and "
                   "composable-motion-primitives.md; implement real compositor-only micro-interactions (sliding active nav/tab indicator, "
                   "tactile press scale, smooth filter/panel transitions, metric/bar reveal with prefers-reduced-motion) and pass "
                   "slopscan.py --require-motion.")
    return "\n".join(out)


def render_json(chosen, excluded, domain, seed, mode, motion_requested: bool = False) -> str:
    refs, groups = reference_picks(domain, seed, chosen[0][1]) if chosen else ([], [])
    return json.dumps({
        "domain": domain, "seed": seed, "excluded": excluded, "device_overlap": mode,
        "motion_requested": motion_requested,
        "design_md_refs": refs, "design_md_groups": groups,
        "candidates": [{**d, "fit_score": score, "fit": fit_label(score)} for score, d in chosen],
    }, indent=2, ensure_ascii=False)


# ---------------------------------------------------------------- selftest

def _assert_diverge(chosen, label: str) -> None:
    ds = [d for _, d in chosen]
    for i in range(len(ds)):
        for j in range(i + 1, len(ds)):
            a, b = ds[i], ds[j]
            assert a["topology"] != b["topology"], f"{label}: same topology {a['id']} {b['id']}"
            assert a["palette"]["temperature"] != b["palette"]["temperature"], f"{label}: same temperature {a['id']} {b['id']}"
            assert a["ground"] != b["ground"], f"{label}: same ground {a['id']} {b['id']}"
            assert a["devices"][0] != b["devices"][0], f"{label}: same primary device {a['id']} {b['id']}"
            assert not set(a["devices"]) & set(b["devices"]), f"{label}: shared device {a['id']} {b['id']}"
            assert b["id"] not in a["not_with"] and a["id"] not in b["not_with"], f"{label}: not_with {a['id']} {b['id']}"
    assert sum(1 for d in ds if d["ground"] == "paper-warm") <= 1, f"{label}: more than one paper-warm"


def selftest() -> int:
    directions = load_directions()
    device_ids, never = parse_devices()
    errs = validate(directions, device_ids, never)
    assert not errs, "validation: " + "; ".join(errs)
    assert len(directions) >= 20 and len(device_ids) >= 28, "corpus too small"
    used = {x for d in directions for x in d["devices"]}
    ground_counts = {g: sum(1 for d in directions if d["ground"] == g) for g in GROUNDS}
    assert all(0 < c <= MAX_PER_GROUND for c in ground_counts.values()), f"ground balance: {ground_counts}"
    assert ground_counts["paper-warm"] <= MAX_PAPER_WARM, f"paper-warm count: {ground_counts}"
    assert len(used) >= 20, "too few distinct devices in use"

    domains = ["sekolah", "koperasi petani kopi", "fintech", "developer tool", "klinik kesehatan",
               "toko online", "event musik", "pemerintah desa", "restoran", "xyz tidak dikenal"]
    results = {}
    for dom in domains:
        for n in (2, 3, 4):
            chosen, _, mode = pick(directions, dom, dom + "-seed", n, [])
            assert len(chosen) == n, f"{dom} n={n}: got {len(chosen)}"
            assert mode == "strict", f"{dom} n={n}: fell back to {mode}"
            _assert_diverge(chosen, f"{dom} n={n}")
        results[dom] = tuple(d["id"] for _, d in pick(directions, dom, dom, 3, [])[0])

    sample = [results[k] for k in ("sekolah", "koperasi petani kopi", "fintech", "developer tool")]
    assert len({frozenset(s) for s in sample}) == 4, f"sample candidate sets coincide: {sample}"
    assert len({s[0] for s in sample}) == 4, f"sample top picks coincide: {sample}"

    # One-ground affinity: every strongly matching direction shares a ground; best fit still leads, others differ.
    forged = [dict(d) for d in directions]
    strong = ["buku-kas", "kartu-indeks", "warung-markisa", "buku-manual"]
    for d in forged:
        if d["id"] in strong:
            d["ground"] = "paper-warm"
            d["domain_affinity"] = ["zzdomain"] + (["zzextra"] if d["id"] == "buku-manual" else [])
    chosen, _, _ = pick(forged, "zzdomain zzextra", "z", 3, [])
    assert len(chosen) == 3 and chosen[0][1]["id"] == "buku-manual", "best fit must lead"
    assert len({d["ground"] for _, d in chosen}) == 3, "forced ground divergence failed"
    _assert_diverge(chosen, "one-ground affinity")
    # English briefs must reach the Indonesian keyword corpus instead of all scoring as wildcards.
    for dom in ("school attendance rollcall", "cooperative savings", "coffee shop pos", "clinic queue"):
        top = pick(directions, dom, dom, 3, [])[0][0]
        assert top[0] > 0, f"English domain {dom!r} still scores as wildcard"
    assert pick(directions, "cooperative savings", "s", 1, [])[0][0][1]["id"] != "senja-sinema", "coop must not lead with cinema"
    # Operational/gov/school directions must not force Georgia serif or motion: none.
    op_ids = {"stempel-dinas", "buku-kas", "rapor-kertas", "tabungan-angka", "klinik-skala"}
    for d in directions:
        if d["id"] in op_ids:
            assert "georgia" not in d["type"]["system"].lower(), f"{d['id']} still prescribes Georgia"
            assert not d["motion"].lower().startswith("none"), f"{d['id']} still disables motion"
    refs, grp = reference_picks("fintech payment dashboard", "s", directions[0])
    assert refs and all((HERE.parent / "references" / "design-md" / r).exists() for r in refs), "design-md picks missing"
    a = pick(directions, "xyz tidak dikenal", "alpha", 3, [])[0]
    b = pick(directions, "xyz tidak dikenal", "alpha", 3, [])[0]
    assert [d["id"] for _, d in a] == [d["id"] for _, d in b], "not deterministic"
    firsts = {pick(directions, "xyz tidak dikenal", f"seed-{k}", 3, [])[0][0][1]["id"] for k in range(12)}
    assert len(firsts) > 1, "seed has no effect on ties"

    with tempfile.TemporaryDirectory() as tmp:
        hist = Path(tmp) / ".maxilun" / "design-history.json"
        assert load_history(hist) == []
        seen = []
        for k in range(WINDOW + 1):
            chosen, excluded, _ = pick(directions, "koperasi petani kopi", "s", 3, load_history(hist))
            top = chosen[0][1]["id"]
            assert top not in excluded, "excluded direction returned"
            for dd in seen[-WINDOW:]:
                assert all(c[1]["id"] != dd for c in chosen), f"recent {dd} reappeared"
            record(hist, top, f"proyek-{k}")
            seen.append(top)
        entries = load_history(hist)
        assert len(entries) == WINDOW + 1 and recent_ids(entries) == seen[-WINDOW:]
        assert seen[0] not in recent_ids(entries), "window did not roll"
        again, excl, _ = pick(directions, "koperasi petani kopi", "s", 3, entries)
        assert all(c[1]["id"] not in excl for c in again)
        for _, d in again:
            assert d["id"] not in seen[-WINDOW:]
    print("selftest ok: %d directions, %d devices (%d in use); grounds: %s; sample sets: %s" % (
        len(directions), len(device_ids), len(used),
        ", ".join(f"{g}={c}" for g, c in ground_counts.items()),
        " | ".join(",".join(s) for s in sample)))
    return 0


# ---------------------------------------------------------------- cli

def main(argv=None) -> int:
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass
    ap = argparse.ArgumentParser(description="Pick divergent design directions.")
    ap.add_argument("--domain", help="free text: domain, audience, product")
    ap.add_argument("--seed", help="free text or project name for tie-breaking (default: domain)")
    ap.add_argument("--n", type=int, default=3, help=f"candidates, 1..{MAX_N} (default 3)")
    ap.add_argument("--history", help=f"history file (default {DEFAULT_HISTORY} in cwd)")
    ap.add_argument("--json", action="store_true", help="emit JSON instead of a markdown table")
    ap.add_argument("--motion-requested", action="store_true", help="user explicitly requested micro-interactions/motion")
    ap.add_argument("--record", metavar="DIRECTION_ID", help="append a chosen direction to history")
    ap.add_argument("--project", help="project name for --record")
    ap.add_argument("--selftest", action="store_true")
    args = ap.parse_args(argv)

    if args.selftest:
        return selftest()

    directions = load_directions()
    hist_path = Path(args.history) if args.history else Path.cwd() / DEFAULT_HISTORY

    if args.record:
        if not args.project:
            ap.error("--record needs --project")
        if args.record not in {d["id"] for d in directions}:
            print(f"unknown direction id: {args.record}", file=sys.stderr)
            return 2
        entry = record(hist_path, args.record, args.project)
        print(f"recorded {entry['direction']} for {entry['project']} in {hist_path}")
        return 0

    if not args.domain:
        ap.error("--domain is required")
    if not 1 <= args.n <= MAX_N:
        ap.error(f"--n must be 1..{MAX_N} (one candidate per palette temperature)")
    seed = args.seed or args.domain
    entries = load_history(hist_path)
    chosen, excluded, mode = pick(directions, args.domain, seed, args.n, entries)
    if args.json:
        print(render_json(chosen, excluded, args.domain, seed, mode, motion_requested=args.motion_requested))
    else:
        print(render_table(chosen, excluded, args.domain, seed, mode, args.n, motion_requested=args.motion_requested))
    return 0 if chosen else 1


if __name__ == "__main__":
    sys.exit(main())
