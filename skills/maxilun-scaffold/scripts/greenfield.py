#!/usr/bin/env python3
"""greenfield.py - starter project generator for maxilun-scaffold.

Writes a small working screen for one of three stacks:
  nextjs    Next.js 15 App Router, Tailwind available, one client component
  vite-php  React + Vite front end talking to a PHP 8 + SQLite API
  gas       Google Apps Script web app that reads and writes a Sheet

The starter shows one job done end to end: list the records, filter them, change a
status. Copy, columns, and sample rows come from --domain and --lang. Nothing on the
screen claims a metric, an uptime, or a health status, because nothing measures one.

The look is deliberately undecided: neutral greys, system font, black buttons. The token
block carries the marker MAXILUN-STARTER-TOKENS, and slopscan.py warns until maxilun-craft
replaces it from the product's own Brief.
"""
import argparse
import html
import json
import re
from pathlib import Path

# --- DOMAINS -----------------------------------------------------------------
# Each row: reference, name, group, value, done?

DOMAINS = {
    "edtech": {
        "format": "score",
        "id": {
            "title": "Nilai Ujian",
            "heading": "Nilai ujian yang belum diperiksa",
            "intro": "Cocokkan nilai dengan lembar jawaban sebelum dibagikan ke wali murid.",
            "cols": ["No. peserta", "Nama", "Kelas", "Nilai", "Status"],
            "open": "Belum diperiksa", "done": "Sudah diperiksa",
            "act": "Tandai sudah diperiksa", "undo": "Periksa ulang",
            "empty_open": "Semua nilai sudah diperiksa.", "empty_done": "Belum ada nilai yang selesai diperiksa.",
        },
        "en": {
            "title": "Exam Scores",
            "heading": "Exam scores to check",
            "intro": "Compare each score with the answer sheet before sending it to parents.",
            "cols": ["Candidate no.", "Name", "Class", "Score", "Status"],
            "open": "To check", "done": "Checked",
            "act": "Mark as checked", "undo": "Check again",
            "empty_open": "Every score has been checked.", "empty_done": "No score has been checked yet.",
        },
        "rows": [
            ["07-014", "Imas Rohaeni", "XI IPA 2", 78.5, False],
            ["07-015", "Teguh Wicaksana", "XI IPA 2", 64, False],
            ["07-016", "Ni Kadek Suartini", "XI IPA 1", 91, True],
            ["07-021", "Yohanes Lele", "XI IPS 3", 55.5, False],
            ["07-022", "Rahmad Harahap", "XI IPS 3", 82, True],
        ],
    },
    "saas": {
        "format": "hours",
        "id": {
            "title": "Tiket Pelanggan",
            "heading": "Tiket yang menunggu jawaban",
            "intro": "Jawab dari yang paling lama menunggu, lalu tutup tiketnya.",
            "cols": ["No. tiket", "Perihal", "Pelanggan", "Menunggu", "Status"],
            "open": "Belum dijawab", "done": "Ditutup",
            "act": "Tutup tiket", "undo": "Buka lagi",
            "empty_open": "Tidak ada tiket yang menunggu.", "empty_done": "Belum ada tiket yang ditutup.",
        },
        "en": {
            "title": "Support Tickets",
            "heading": "Tickets waiting for a reply",
            "intro": "Answer the longest wait first, then close the ticket.",
            "cols": ["Ticket no.", "Subject", "Customer", "Waiting", "Status"],
            "open": "Unanswered", "done": "Closed",
            "act": "Close ticket", "undo": "Reopen",
            "empty_open": "No tickets are waiting.", "empty_done": "No ticket has been closed yet.",
        },
        "rows": [
            ["T-318", {"id": "Faktur Maret terkirim dua kali", "en": "March invoice sent twice"}, "CV Sumber Rejeki", 26, False],
            ["T-321", {"id": "Tidak bisa mengganti nomor HP", "en": "Cannot change phone number"}, "Klinik Mawar", 9, False],
            ["T-322", {"id": "Minta salinan kontrak", "en": "Needs a copy of the contract"}, "PT Tirta Laras", 5, False],
            ["T-315", {"id": "Kolom PPN kosong di ekspor", "en": "Tax column empty in export"}, "UD Karya Baru", 31, True],
        ],
    },
    "ledger": {
        "format": "idr",
        "id": {
            "title": "Buku Kas",
            "heading": "Transaksi yang belum dicocokkan",
            "intro": "Cocokkan setiap transaksi dengan mutasi rekening sebelum kas ditutup.",
            "cols": ["No. bukti", "Uraian", "Cara bayar", "Jumlah", "Status"],
            "open": "Belum cocok", "done": "Cocok",
            "act": "Tandai cocok", "undo": "Batalkan",
            "empty_open": "Semua transaksi sudah cocok.", "empty_done": "Belum ada transaksi yang dicocokkan.",
        },
        "en": {
            "title": "Cash Book",
            "heading": "Transactions to reconcile",
            "intro": "Match each transaction to the bank statement before closing the day.",
            "cols": ["Voucher no.", "Description", "Paid by", "Amount", "Status"],
            "open": "Unmatched", "done": "Matched",
            "act": "Mark as matched", "undo": "Undo match",
            "empty_open": "Every transaction is matched.", "empty_done": "No transaction has been matched yet.",
        },
        "rows": [
            ["BK-0412", {"id": "Simpanan wajib, Ibu Karsih", "en": "Member dues, Ibu Karsih"}, "QRIS", 50000, False],
            ["BK-0413", {"id": "Beli pupuk urea 6 karung", "en": "Six sacks of urea"}, {"id": "Tunai", "en": "Cash"}, 1080000, False],
            ["BK-0414", {"id": "Angsuran pinjaman, Pak Wardi", "en": "Loan instalment, Pak Wardi"}, "Transfer BRI", 325000, True],
            ["BK-0415", {"id": "Token listrik gudang", "en": "Warehouse electricity"}, {"id": "Tunai", "en": "Cash"}, 202500, False],
        ],
    },
}

COMMON = {
    "id": {
        "all": "Semua", "filter": "Saring menurut status", "action": "Tindakan", "saving": "Menyimpan",
        "loading": "Mengambil data", "retry": "Coba lagi", "empty_all": "Belum ada data.",
        "load_error": "Data tidak bisa diambil. Periksa koneksi, lalu coba lagi.",
        "save_error": "Status belum tersimpan. Coba lagi.",
        "sample_memory": "Ini data contoh dari {file}. Perubahan hilang saat halaman dimuat ulang.",
        "sample_db": "Ini data contoh yang diisi oleh {file}. Hapus sebelum dipakai.",
    },
    "en": {
        "all": "All", "filter": "Filter by status", "action": "Action", "saving": "Saving",
        "loading": "Loading records", "retry": "Try again", "empty_all": "No records yet.",
        "load_error": "The records could not be loaded. Check the connection, then try again.",
        "save_error": "The status was not saved. Try again.",
        "sample_memory": "This is sample data from {file}. Changes are lost when the page reloads.",
        "sample_db": "This is sample data added by {file}. Delete it before real use.",
    },
}

# --- SHARED STYLES -----------------------------------------------------------

STYLES = """/* MAXILUN-STARTER-TOKENS: no visual direction has been chosen yet.
   Replace this block from the Craft Brief, then delete this comment. */
:root {
  color-scheme: light;
  --font-ui: system-ui, sans-serif;
  --bg: #f7f7f7;
  --surface: #ffffff;
  --line: #d9d9d9;
  --text: #1c1c1c;
  --text-2: #595959;
  --accent: #1c1c1c;
  --accent-ink: #ffffff;
  --bad: #a3221b;
  --r: 4px;
}

*, *::before, *::after { box-sizing: border-box; }
body { margin: 0; background: var(--bg); color: var(--text); font: 16px/1.5 var(--font-ui); }
.page { max-width: 1040px; margin: 0 auto; padding: 24px 16px 48px; }
.app-name { margin: 0; font-size: 14px; color: var(--text-2); }
h1 { margin: 24px 0 4px; font-size: 28px; line-height: 1.2; font-weight: 600; text-wrap: balance; }
.intro { margin: 0; max-width: 60ch; color: var(--text-2); }
.filters { display: flex; flex-wrap: wrap; gap: 8px; margin: 24px 0 12px; }
button { min-height: 44px; padding: 8px 16px; border: 1px solid var(--line); border-radius: var(--r);
  background: var(--surface); color: var(--text); font: inherit; font-size: 14px; cursor: pointer;
  transition: background-color 120ms, transform 120ms; }
button:hover { background: var(--bg); }
button:active { transform: translateY(1px); }
button:disabled { cursor: progress; color: var(--text-2); }
button[aria-pressed="true"] { border-color: var(--accent); background: var(--accent); color: var(--accent-ink); }
:focus-visible { outline: 2px solid var(--text); outline-offset: 2px; }
table { width: 100%; border-collapse: collapse; background: var(--surface); border-block: 1px solid var(--line); }
th, td { padding: 12px 8px; border-bottom: 1px solid var(--line); text-align: left; vertical-align: middle; }
th { font-size: 14px; font-weight: 500; color: var(--text-2); }
tr:last-child td { border-bottom: 0; }
.num { padding-right: 24px; text-align: right; font-variant-numeric: tabular-nums; white-space: nowrap; }
.act { width: 1%; white-space: nowrap; text-align: right; }
.ref { color: var(--text-2); font-variant-numeric: tabular-nums; white-space: nowrap; }
.notice { padding: 24px 8px; background: var(--surface); border-block: 1px solid var(--line); }
.notice p { margin: 0 0 12px; }
.notice p:last-child { margin: 0; }
.error { margin: 12px 0; color: var(--bad); }
.sample { margin: 16px 0 0; font-size: 14px; color: var(--text-2); }
.sr-only { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); white-space: nowrap; }

/* Phones: each record becomes a block. The name gets the full width, so a long one wraps between words. */
@media (max-width: 720px) {
  thead { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); }
  table, tbody { display: block; }
  tr { display: grid; grid-template-columns: minmax(0, 1fr) auto; gap: 4px 16px; padding: 16px 12px; border-bottom: 1px solid var(--line); }
  tr:last-child { border-bottom: 0; }
  td { padding: 0; border: 0; font-size: 14px; }
  .name { grid-column: 1 / -1; order: -2; font-size: 16px; font-weight: 600; overflow-wrap: break-word; }
  .group { order: -1; }
  .num { order: -1; padding: 0; font-size: 16px; }
  .act { grid-column: 1 / -1; width: auto; margin-top: 8px; }
  .act button { width: 100%; }
}

@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after { transition: none !important; animation: none !important; }
}
"""

# --- REACT -------------------------------------------------------------------

DATA_TS = """export interface Item {
  id: number;
  ref: string;
  name: string;
  group: string;
  value: number;
  done: boolean;
}

/** Sample rows. Replace with the real source before release. */
export const SAMPLE_ITEMS: Item[] = {ROWS};
"""

COPY_TS = """/** Every word on the screen, in one place, so wording can be edited without touching the components. */
export const LOCALE = {LOCALE};

export const COPY = {COPY};

export function formatValue(value: number): string {
  return {FORMAT};
}
"""

TABLE_TSX = """"use client";

import { useState } from "react";
import { COPY, formatValue } from "{LIB}copy";
import type { Item } from "{LIB}data";

type Filter = "open" | "done" | "all";

export function RecordTable({
  initialItems,
  save,
}: {
  initialItems: Item[];
  /** Persists the new status. Without it, changes live in memory only. */
  save?: (id: number, done: boolean) => Promise<void>;
}) {
  const [items, setItems] = useState(initialItems);
  const [filter, setFilter] = useState<Filter>("open");
  const [savingId, setSavingId] = useState<number | null>(null);
  const [failed, setFailed] = useState(false);
  const [announcement, setAnnouncement] = useState("");

  const openCount = items.filter((item) => !item.done).length;
  const filters: { id: Filter; label: string; count: number }[] = [
    { id: "open", label: COPY.open, count: openCount },
    { id: "done", label: COPY.done, count: items.length - openCount },
    { id: "all", label: COPY.all, count: items.length },
  ];
  const visible = items.filter((item) => filter === "all" || item.done === (filter === "done"));
  const emptyText = items.length === 0 ? COPY.empty_all : filter === "done" ? COPY.empty_done : COPY.empty_open;

  async function setDone(item: Item, done: boolean) {
    setFailed(false);
    setSavingId(item.id);
    try {
      await save?.(item.id, done);
      setItems((current) => current.map((it) => (it.id === item.id ? { ...it, done } : it)));
      setAnnouncement(`${item.name}: ${done ? COPY.done : COPY.open}`);
    } catch {
      setFailed(true);
    } finally {
      setSavingId(null);
    }
  }

  return (
    <>
      <div className="filters" role="group" aria-label={COPY.filter}>
        {filters.map((f) => (
          <button key={f.id} type="button" aria-pressed={filter === f.id} onClick={() => setFilter(f.id)}>
            {f.label} ({f.count})
          </button>
        ))}
      </div>

      {failed && <p className="error" role="alert">{COPY.save_error}</p>}
      <p className="sr-only" role="status">{announcement}</p>

      {visible.length === 0 ? (
        <div className="notice"><p>{emptyText}</p></div>
      ) : (
        <table>
          <thead>
            <tr>
              <th scope="col">{COPY.cols[0]}</th>
              <th scope="col">{COPY.cols[1]}</th>
              <th scope="col">{COPY.cols[2]}</th>
              <th scope="col" className="num">{COPY.cols[3]}</th>
              <th scope="col">{COPY.cols[4]}</th>
              <th scope="col"><span className="sr-only">{COPY.action}</span></th>
            </tr>
          </thead>
          <tbody>
            {visible.map((item) => (
              <tr key={item.id}>
                <td className="ref">{item.ref}</td>
                <td className="name">{item.name}</td>
                <td className="group">{item.group}</td>
                <td className="num">{formatValue(item.value)}</td>
                <td>{item.done ? COPY.done : COPY.open}</td>
                <td className="act">
                  <button
                    type="button"
                    disabled={savingId !== null}
                    aria-label={`${item.done ? COPY.undo : COPY.act}: ${item.name}`}
                    onClick={() => setDone(item, !item.done)}
                  >
                    {savingId === item.id ? COPY.saving : item.done ? COPY.undo : COPY.act}
                  </button>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      )}
    </>
  );
}
"""

NEXT_PACKAGE = {
    "version": "0.1.0", "private": True,
    "scripts": {"dev": "next dev", "build": "next build", "start": "next start", "typecheck": "tsc --noEmit"},
    # Next.js 15.0.0-15.5.6 and React 19.0.0-19.2.0 are open to remote code execution (CVE-2025-66478).
    "dependencies": {"next": "^15.5.7", "react": "^19.2.3", "react-dom": "^19.2.3"},
    "devDependencies": {"@types/node": "^22", "@types/react": "^19", "@types/react-dom": "^19",
                        "postcss": "^8.4.49", "tailwindcss": "^3.4.17", "typescript": "^5.6.0"},
}
VITE_PACKAGE = {
    "version": "0.1.0", "private": True, "type": "module",
    "scripts": {"dev": "vite", "build": "tsc --noEmit && vite build", "preview": "vite preview"},
    "dependencies": {"react": "^19.2.3", "react-dom": "^19.2.3"},
    "devDependencies": {"@types/react": "^19", "@types/react-dom": "^19", "@vitejs/plugin-react": "^4.3.4",
                        "postcss": "^8.4.49", "tailwindcss": "^3.4.17", "typescript": "^5.6.0", "vite": "^6.0.0"},
}
NEXT_TSCONFIG = {
    "compilerOptions": {
        "target": "ES2022", "lib": ["dom", "dom.iterable", "es2022"], "strict": True, "noEmit": True,
        "skipLibCheck": True, "esModuleInterop": True, "module": "esnext", "moduleResolution": "bundler",
        "resolveJsonModule": True, "isolatedModules": True, "jsx": "preserve", "incremental": True,
        "plugins": [{"name": "next"}], "paths": {"@/*": ["./*"]},
    },
    "include": ["next-env.d.ts", "**/*.ts", "**/*.tsx", ".next/types/**/*.ts"], "exclude": ["node_modules"],
}
VITE_TSCONFIG = {
    "compilerOptions": {
        "target": "ES2022", "lib": ["dom", "dom.iterable", "es2022"], "strict": True, "noEmit": True,
        "skipLibCheck": True, "module": "esnext", "moduleResolution": "bundler", "isolatedModules": True,
        "jsx": "react-jsx", "types": ["vite/client"],
    },
    "include": ["src"],
}

POSTCSS = """export default { plugins: { tailwindcss: {} } };
"""

TAILWIND = """import type { Config } from "tailwindcss";

// Utilities read the same tokens as the stylesheet, so a change to :root reaches both.
export default {
  content: {CONTENT},
  theme: {
    extend: {
      colors: {
        bg: "var(--bg)",
        surface: "var(--surface)",
        line: "var(--line)",
        ink: "var(--text)",
        "ink-2": "var(--text-2)",
        accent: "var(--accent)",
        "accent-ink": "var(--accent-ink)",
        bad: "var(--bad)",
      },
      borderRadius: { DEFAULT: "var(--r)" },
      fontFamily: { sans: ["var(--font-ui)"] },
    },
  },
} satisfies Config;
"""

TAILWIND_CSS = "@tailwind base;\n@tailwind components;\n@tailwind utilities;\n\n"

NEXT_LAYOUT = """import type { Metadata } from "next";
import type { ReactNode } from "react";
import { COPY, LOCALE } from "@/lib/copy";
import "./globals.css";

export const metadata: Metadata = { title: COPY.app_name, description: COPY.intro };

export default function RootLayout({ children }: { children: ReactNode }) {
  return (
    <html lang={LOCALE}>
      <body>{children}</body>
    </html>
  );
}
"""

NEXT_PAGE = """import { RecordTable } from "@/components/RecordTable";
import { COPY } from "@/lib/copy";
import { SAMPLE_ITEMS } from "@/lib/data";

export default function HomePage() {
  return (
    <main className="page">
      <p className="app-name">{COPY.app_name}</p>
      <h1>{COPY.heading}</h1>
      <p className="intro">{COPY.intro}</p>
      <RecordTable initialItems={SAMPLE_ITEMS} />
      <p className="sample">{COPY.sample}</p>
    </main>
  );
}
"""

VITE_CONFIG = """import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

// The proxy keeps the browser on one origin, so the API needs no CORS headers.
export default defineConfig({
  plugins: [react()],
  server: { proxy: { "/api": "http://localhost:8000" } },
});
"""

VITE_INDEX = """<!DOCTYPE html>
<html lang="{lang}">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{title}</title>
</head>
<body>
  <div id="root"></div>
  <script type="module" src="/src/main.tsx"></script>
</body>
</html>
"""

VITE_MAIN = """import { StrictMode } from "react";
import { createRoot } from "react-dom/client";
import App from "./App";
import "./index.css";

createRoot(document.getElementById("root")!).render(
  <StrictMode>
    <App />
  </StrictMode>,
);
"""

VITE_APP = """import { useCallback, useEffect, useState } from "react";
import { RecordTable } from "./components/RecordTable";
import { fetchItems, saveDone, type Item } from "./lib/data";
import { COPY } from "./lib/copy";

type Load = { state: "loading" } | { state: "error" } | { state: "ready"; items: Item[] };

export default function App() {
  const [load, setLoad] = useState<Load>({ state: "loading" });

  const reload = useCallback((signal?: AbortSignal) => {
    setLoad({ state: "loading" });
    fetchItems(signal)
      .then((items) => setLoad({ state: "ready", items }))
      .catch(() => {
        if (!signal?.aborted) setLoad({ state: "error" });
      });
  }, []);

  useEffect(() => {
    const controller = new AbortController();
    reload(controller.signal);
    return () => controller.abort();
  }, [reload]);

  return (
    <main className="page">
      <p className="app-name">{COPY.app_name}</p>
      <h1>{COPY.heading}</h1>
      <p className="intro">{COPY.intro}</p>
      {load.state === "loading" && <p role="status">{COPY.loading}</p>}
      {load.state === "error" && (
        <div className="notice" role="alert">
          <p>{COPY.load_error}</p>
          <button type="button" onClick={() => reload()}>{COPY.retry}</button>
        </div>
      )}
      {load.state === "ready" && (
        <>
          <RecordTable initialItems={load.items} save={saveDone} />
          <p className="sample">{COPY.sample}</p>
        </>
      )}
    </main>
  );
}
"""

VITE_DATA = """export interface Item {
  id: number;
  ref: string;
  name: string;
  group: string;
  value: number;
  done: boolean;
}

export async function fetchItems(signal?: AbortSignal): Promise<Item[]> {
  const res = await fetch("/api/items", { signal });
  if (!res.ok) throw new Error(`GET /api/items returned ${res.status}`);
  return res.json();
}

export async function saveDone(id: number, done: boolean): Promise<void> {
  const res = await fetch(`/api/items/${id}`, {
    method: "PATCH",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ done }),
  });
  if (!res.ok) throw new Error(`PATCH /api/items/${id} returned ${res.status}`);
}
"""

# --- PHP ---------------------------------------------------------------------

PHP_INDEX = """<?php
declare(strict_types=1);

// Starter API with no login. Add authentication before it leaves localhost.
require_once __DIR__ . '/config/db.php';

function respond(mixed $body, int $status = 200): never {
    http_response_code($status);
    header('Content-Type: application/json; charset=UTF-8');
    echo json_encode($body, JSON_UNESCAPED_UNICODE | JSON_THROW_ON_ERROR);
    exit;
}

set_exception_handler(function (Throwable $e): void {
    error_log((string) $e);
    respond(['error' => 'internal_error'], 500);
});

$method = $_SERVER['REQUEST_METHOD'];
$path = preg_replace('#^/api#', '', (string) parse_url($_SERVER['REQUEST_URI'], PHP_URL_PATH));

if ($method === 'GET' && $path === '/items') {
    $rows = db()->query('SELECT id, ref, name, grp, value, done FROM items ORDER BY id')->fetchAll();
    respond(array_map(fn (array $r): array => [
        'id' => (int) $r['id'], 'ref' => $r['ref'], 'name' => $r['name'],
        'group' => $r['grp'], 'value' => (float) $r['value'], 'done' => (bool) $r['done'],
    ], $rows));
}

if ($method === 'PATCH' && preg_match('#^/items/(\\d+)$#', $path, $m)) {
    $body = json_decode((string) file_get_contents('php://input'), true);
    if (!is_array($body) || !is_bool($body['done'] ?? null)) {
        respond(['error' => 'done must be true or false'], 422);
    }
    $exists = db()->prepare('SELECT 1 FROM items WHERE id = ?');
    $exists->execute([(int) $m[1]]);
    if (!$exists->fetchColumn()) {
        respond(['error' => 'item not found'], 404);
    }
    db()->prepare('UPDATE items SET done = ? WHERE id = ?')->execute([(int) $body['done'], (int) $m[1]]);
    respond(['id' => (int) $m[1], 'done' => $body['done']]);
}

if ($method === 'GET' && $path === '/health') {
    db()->query('SELECT 1');
    respond(['database' => 'ok']);
}

respond(['error' => 'not found'], 404);
"""

PHP_DB = """<?php
declare(strict_types=1);

function db(): PDO {
    static $pdo = null;
    if ($pdo !== null) {
        return $pdo;
    }
    // Kept outside api/, which is the web root, so the file cannot be downloaded.
    $pdo = new PDO('sqlite:' . dirname(__DIR__, 2) . '/database.sqlite', options: [
        PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION,
        PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC,
    ]);
    $pdo->exec('PRAGMA journal_mode = WAL');
    $pdo->exec('PRAGMA busy_timeout = 5000');
    $pdo->exec('CREATE TABLE IF NOT EXISTS items (
        id INTEGER PRIMARY KEY,
        ref TEXT NOT NULL UNIQUE,
        name TEXT NOT NULL,
        grp TEXT NOT NULL,
        value REAL NOT NULL,
        done INTEGER NOT NULL DEFAULT 0 CHECK (done IN (0, 1))
    )');
    if ((int) $pdo->query('SELECT COUNT(*) FROM items')->fetchColumn() === 0) {
        // Sample rows. Delete this block before real use.
        $insert = $pdo->prepare('INSERT OR IGNORE INTO items (ref, name, grp, value, done) VALUES (?, ?, ?, ?, ?)');
        foreach ({ROWS} as $row) {
            $insert->execute($row);
        }
    }
    return $pdo;
}
"""

# --- GOOGLE APPS SCRIPT ------------------------------------------------------

GAS_CODE = """var SHEET_NAME = 'Data';
var HEADER = ['ref', 'name', 'group', 'value', 'done'];

function doGet() {
  return HtmlService.createHtmlOutputFromFile('index')
    .setTitle({TITLE})
    .addMetaTag('viewport', 'width=device-width, initial-scale=1');
}

/** Run once from the editor. Creates the Data sheet with sample rows; does nothing if it exists. */
function setupSheet() {
  var ss = SpreadsheetApp.getActiveSpreadsheet();
  if (ss.getSheetByName(SHEET_NAME)) return;
  var rows = [HEADER].concat({ROWS});
  // Text format first, or Sheets turns a reference such as 07-014 into a date.
  var sheet = ss.insertSheet(SHEET_NAME);
  sheet.getRange('A:C').setNumberFormat('@');
  sheet.getRange(1, 1, rows.length, HEADER.length).setValues(rows);
}

function getSheet_() {
  var sheet = SpreadsheetApp.getActiveSpreadsheet().getSheetByName(SHEET_NAME);
  if (!sheet) throw new Error('Sheet "' + SHEET_NAME + '" not found. Run setupSheet() once.');
  return sheet;
}

function apiGetItems() {
  return getSheet_().getDataRange().getValues().slice(1)
    .filter(function (r) { return r[0] !== ''; })
    .map(function (r) {
      return { ref: String(r[0]), name: String(r[1]), group: String(r[2]), value: Number(r[3]), done: r[4] === true };
    });
}

/** Finds the row by its reference, not its position, because someone may have sorted the sheet. */
function apiSetDone(ref, done) {
  if (typeof done !== 'boolean') throw new Error('done must be true or false');
  var lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    var sheet = getSheet_();
    var refs = sheet.getRange(1, 1, sheet.getLastRow(), 1).getValues();
    for (var i = 1; i < refs.length; i++) {
      if (String(refs[i][0]) === ref) {
        sheet.getRange(i + 1, HEADER.length).setValue(done);
        SpreadsheetApp.flush();
        return;
      }
    }
    throw new Error('Record ' + ref + ' not found');
  } finally {
    lock.releaseLock();
  }
}
"""

GAS_MANIFEST = {
    "timeZone": "Asia/Jakarta", "exceptionLogging": "STACKDRIVER", "runtimeVersion": "V8",
    "oauthScopes": ["https://www.googleapis.com/auth/spreadsheets.currentonly"],
    "webapp": {"executeAs": "USER_DEPLOYING", "access": "MYSELF"},
}

GAS_INDEX = """<!DOCTYPE html>
<html lang="{lang}">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title}</title>
  <style>
{styles}  </style>
</head>
<body>
  <main class="page">
    <p class="app-name">{title}</p>
    <h1>{heading}</h1>
    <p class="intro">{intro}</p>
    <div class="filters" id="filters" role="group"></div>
    <p class="error" id="error" role="alert" hidden></p>
    <p class="sr-only" id="announce" role="status"></p>
    <div id="records"></div>
    <p class="sample" id="sample" hidden></p>
  </main>
  <script>
    var COPY = {copy};
    var SAMPLE_ITEMS = {rows};
    // Opened as a local file there is no server, so the page runs on the sample rows above.
    var onServer = typeof google !== 'undefined' && google.script && google.script.run;
    var items = [], filter = 'open', savingRef = null;

    function byId(id) { return document.getElementById(id); }
    function formatValue(value) { return {format}; }

    // Sheet values go in as text, never as HTML, so a cell cannot inject markup.
    function el(tag, className, text) {
      var node = document.createElement(tag);
      if (className) node.className = className;
      if (text !== undefined) node.textContent = text;
      return node;
    }

    function button(label, className, onClick) {
      var node = el('button', className, label);
      node.type = 'button';
      node.addEventListener('click', onClick);
      return node;
    }

    function call(name, args, onDone, onFail) {
      if (!onServer) { setTimeout(onDone, 0, name === 'apiGetItems' ? SAMPLE_ITEMS : undefined); return; }
      var run = google.script.run.withSuccessHandler(onDone).withFailureHandler(onFail);
      run[name].apply(run, args);
    }

    function showNotice(text, retry) {
      var box = el('div', 'notice');
      box.appendChild(el('p', '', text));
      if (retry) box.appendChild(button(COPY.retry, '', load));
      byId('records').replaceChildren(box);
    }

    function showError(text) {
      byId('error').textContent = text;
      byId('error').hidden = !text;
    }

    function load() {
      byId('filters').replaceChildren();
      showNotice(COPY.loading);
      call('apiGetItems', [], function (rows) { items = rows; render(); },
        function () { showNotice(COPY.load_error, true); });
    }

    function setDone(item, done) {
      savingRef = item.ref;
      showError('');
      render();
      call('apiSetDone', [item.ref, done], function () {
        item.done = done;
        savingRef = null;
        byId('announce').textContent = item.name + ': ' + (done ? COPY.done : COPY.open);
        render();
      }, function () {
        savingRef = null;
        showError(COPY.save_error);
        render();
      });
    }

    function render() {
      var open = items.filter(function (i) { return !i.done; }).length;
      var groups = [['open', COPY.open, open], ['done', COPY.done, items.length - open], ['all', COPY.all, items.length]];
      byId('filters').replaceChildren.apply(byId('filters'), groups.map(function (g) {
        var node = button(g[1] + ' (' + g[2] + ')', '', function () { filter = g[0]; render(); });
        node.setAttribute('aria-pressed', String(filter === g[0]));
        return node;
      }));

      var visible = items.filter(function (i) { return filter === 'all' || i.done === (filter === 'done'); });
      if (!visible.length) {
        showNotice(!items.length ? COPY.empty_all : filter === 'done' ? COPY.empty_done : COPY.empty_open);
        return;
      }
      var table = el('table'), head = el('tr'), body = el('tbody');
      COPY.cols.forEach(function (label, i) {
        var th = el('th', i === 3 ? 'num' : '', label);
        th.scope = 'col';
        head.appendChild(th);
      });
      var last = el('th');
      last.scope = 'col';
      last.appendChild(el('span', 'sr-only', COPY.action));
      head.appendChild(last);
      table.appendChild(el('thead')).appendChild(head);

      visible.forEach(function (item) {
        var row = el('tr'), cell = el('td', 'act');
        row.append(el('td', 'ref', item.ref), el('td', 'name', item.name), el('td', 'group', item.group),
          el('td', 'num', formatValue(item.value)), el('td', '', item.done ? COPY.done : COPY.open));
        var label = item.done ? COPY.undo : COPY.act;
        var action = button(savingRef === item.ref ? COPY.saving : label, '',
          function () { setDone(item, !item.done); });
        action.disabled = savingRef !== null;
        action.setAttribute('aria-label', label + ': ' + item.name);
        cell.appendChild(action);
        row.appendChild(cell);
        body.appendChild(row);
      });
      table.appendChild(body);
      byId('records').replaceChildren(table);
    }

    byId('filters').setAttribute('aria-label', COPY.filter);
    byId('sample').textContent = onServer ? COPY.sample_server : COPY.sample_local;
    byId('sample').hidden = false;
    load();
  </script>
</body>
</html>
"""


# --- BUILD -------------------------------------------------------------------

def write_file(path: Path, content: str):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="\n") as fh:
        fh.write(content.rstrip("\n") + "\n")
    print(f"  [created] {path.name}")


def to_json(value, indent=2) -> str:
    return json.dumps(value, ensure_ascii=False, indent=indent)


def build(domain: str, lang: str, title: str):
    """Return (words for the screen, sample rows, JS expression that formats a value)."""
    d = DOMAINS[domain]
    words = dict(COMMON[lang], **d[lang])
    words["app_name"] = title or words.pop("title")
    words.pop("title", None)

    def text(v):
        return v[lang] if isinstance(v, dict) else v

    rows = [[text(v) for v in row] for row in d["rows"]]
    locale = "id-ID" if lang == "id" else "en-GB"
    unit = "jam" if lang == "id" else "h"
    formats = {
        "score": f'value.toLocaleString("{locale}", {{ minimumFractionDigits: 1 }})',
        "hours": f'value.toLocaleString("{locale}") + " {unit}"',
        "idr": '"Rp " + value.toLocaleString("id-ID")',
    }
    return words, rows, formats[d["format"]]


def with_sample(words: dict, key: str, file: str) -> dict:
    out = {k: v for k, v in words.items() if not k.startswith("sample_")}
    out["sample"] = words[key].format(file=file)
    return out


def react_copy(words: dict, fmt: str, lang: str) -> str:
    return (COPY_TS.replace("{LOCALE}", to_json(lang)).replace("{COPY}", to_json(words)).replace("{FORMAT}", fmt))


def slug(name: str) -> str:
    return re.sub(r"[^a-z0-9._-]+", "-", name.lower()).strip("-._") or "my-app"


def scaffold_nextjs(target: Path, name: str, title: str = "", domain: str = "saas", lang: str = "id"):
    words, rows, fmt = build(domain, lang, title)
    keys = ["ref", "name", "group", "value", "done"]
    items = [dict({"id": i}, **dict(zip(keys, r))) for i, r in enumerate(rows, 1)]
    write_file(target / "package.json", to_json({"name": slug(name), **NEXT_PACKAGE}))
    write_file(target / "tsconfig.json", to_json(NEXT_TSCONFIG))
    write_file(target / "postcss.config.mjs", POSTCSS)
    write_file(target / "tailwind.config.ts",
               TAILWIND.replace("{CONTENT}", '["./app/**/*.{ts,tsx}", "./components/**/*.{ts,tsx}"]'))
    write_file(target / ".gitignore", "node_modules\n.next\n*.tsbuildinfo\nnext-env.d.ts\n.env*.local\n")
    write_file(target / "app" / "globals.css", TAILWIND_CSS + STYLES)
    write_file(target / "app" / "layout.tsx", NEXT_LAYOUT)
    write_file(target / "app" / "page.tsx", NEXT_PAGE)
    write_file(target / "components" / "RecordTable.tsx", TABLE_TSX.replace("{LIB}", "@/lib/"))
    write_file(target / "lib" / "copy.ts", react_copy(with_sample(words, "sample_memory", "lib/data.ts"), fmt, lang))
    write_file(target / "lib" / "data.ts", DATA_TS.replace("{ROWS}", to_json(items)))


def scaffold_vite_php(target: Path, name: str, title: str = "", domain: str = "saas", lang: str = "id"):
    words, rows, fmt = build(domain, lang, title)
    fe, api = target / "frontend", target / "api"
    write_file(target / ".gitignore", "node_modules\ndist\n*.tsbuildinfo\ndatabase.sqlite*\n")
    write_file(fe / "package.json", to_json({"name": slug(name) + "-frontend", **VITE_PACKAGE}))
    write_file(fe / "tsconfig.json", to_json(VITE_TSCONFIG))
    write_file(fe / "vite.config.ts", VITE_CONFIG)
    write_file(fe / "postcss.config.js", POSTCSS)
    write_file(fe / "tailwind.config.ts", TAILWIND.replace("{CONTENT}", '["./index.html", "./src/**/*.{ts,tsx}"]'))
    write_file(fe / "index.html", VITE_INDEX.replace("{lang}", lang).replace("{title}", html.escape(words["app_name"])))
    write_file(fe / "src" / "main.tsx", VITE_MAIN)
    write_file(fe / "src" / "App.tsx", VITE_APP)
    write_file(fe / "src" / "index.css", TAILWIND_CSS + STYLES)
    write_file(fe / "src" / "components" / "RecordTable.tsx", TABLE_TSX.replace("{LIB}", "../lib/"))
    write_file(fe / "src" / "lib" / "copy.ts",
               react_copy(with_sample(words, "sample_db", "api/config/db.php"), fmt, lang))
    write_file(fe / "src" / "lib" / "data.ts", VITE_DATA)

    def php(v):
        if isinstance(v, str):
            return "'" + v.replace("\\", "\\\\").replace("'", "\\'") + "'"
        return str(int(v)) if isinstance(v, bool) else repr(v)

    php_rows = "[\n" + "".join("            [" + ", ".join(map(php, r)) + "],\n" for r in rows) + "        ]"
    write_file(api / "index.php", PHP_INDEX)
    write_file(api / "config" / "db.php", PHP_DB.replace("{ROWS}", php_rows))


def scaffold_gas(target: Path, name: str, title: str = "", domain: str = "saas", lang: str = "id"):
    words, rows, fmt = build(domain, lang, title)
    keys = ["ref", "name", "group", "value", "done"]
    copy = {k: v for k, v in words.items() if not k.startswith("sample_")}
    copy["sample_local"] = words["sample_memory"].format(file="index.html")
    copy["sample_server"] = words["sample_db"].format(file="setupSheet()")

    def in_script(value):
        # "</script>" inside a string would close the tag.
        return to_json(value, None).replace("</", "<\\/")

    page = GAS_INDEX
    for key, value in {
        "{lang}": lang, "{heading}": html.escape(words["heading"]), "{intro}": html.escape(words["intro"]),
        "{styles}": "".join("    " + ln + "\n" if ln else "\n" for ln in STYLES.splitlines()),
        "{format}": fmt, "{copy}": in_script(copy), "{rows}": in_script([dict(zip(keys, r)) for r in rows]),
        "{title}": html.escape(words["app_name"]),
    }.items():
        page = page.replace(key, value)
    write_file(target / "Code.gs",
               GAS_CODE.replace("{TITLE}", to_json(words["app_name"], None)).replace("{ROWS}", to_json(rows, None)))
    write_file(target / "index.html", page)
    write_file(target / "appsscript.json", to_json(GAS_MANIFEST))


def main():
    parser = argparse.ArgumentParser(description="Generate a small working starter project")
    parser.add_argument("target", nargs="?", default=".", help="Target project root directory")
    parser.add_argument("--stack", choices=["nextjs", "vite-php", "gas"], default="nextjs", help="Technology stack")
    parser.add_argument("--domain", choices=sorted(DOMAINS), default="saas", help="Sample subject for the screen")
    parser.add_argument("--lang", choices=["id", "en"], default="id", help="Language of every word on the screen")
    parser.add_argument("--name", default="my-app", help="Package name")
    parser.add_argument("--title", default="", help="Product name shown on the page (default: from the domain)")
    args = parser.parse_args()

    target = Path(args.target).resolve()
    target.mkdir(parents=True, exist_ok=True)
    print(f"[maxilun-scaffold] {args.stack}, {args.domain}, {args.lang} -> {target}")
    {"nextjs": scaffold_nextjs, "vite-php": scaffold_vite_php, "gas": scaffold_gas}[args.stack](
        target, args.name, args.title, domain=args.domain, lang=args.lang)

    print("\nRun it:")
    if args.stack == "nextjs":
        print("  npm install && npm run dev")
    elif args.stack == "vite-php":
        print("  Terminal 1: php -S localhost:8000 -t api api/index.php")
        print("  Terminal 2: cd frontend && npm install && npm run dev")
    else:
        print("  Open index.html in a browser to try it on the sample rows.")
        print("  To deploy: open a Google Sheet > Extensions > Apps Script, add the three files,")
        print("  run setupSheet() once, then Deploy > New deployment > Web app.")
    print("\nThe design is not done. The token block is a neutral stand-in: run maxilun-craft to write the")
    print("Brief and replace it, and replace the sample rows. slopscan.py warns until the block is gone.")


if __name__ == "__main__":
    main()
