#!/usr/bin/env python3
"""greenfield.py - Deterministic starter code generator for Maxilun Scaffold.

Generates runnable, slop-free greenfield applications across 3 stacks
and 3 distinct domain archetypes (edtech, saas, ledger):
  1. nextjs: Next.js 15 App Router (RSC page shell + leaf Client Islands) + Tailwind CSS + Lucide + Motion
  2. vite-php: Decoupled React Vite SPA + PHP 8+ REST API (PDO SQLite in WAL mode)
  3. gas: Google Apps Script Web App (Code.gs + index.html + local_preview.html)

Uses canonical tokens (`tokens.md`), Origin non-saturated fonts via `next/font`,
and GPU-composited micro-interactions (`motion/react` `LazyMotion` + RAF pointer/hold controls).
"""
import argparse
from pathlib import Path

# --- CORE CONFIG TEMPLATES ---

NEXTJS_PACKAGE_JSON = """{
  "name": "{name}",
  "version": "0.1.0",
  "private": true,
  "scripts": {
    "dev": "next dev",
    "build": "next build",
    "start": "next start",
    "lint": "next lint"
  },
  "dependencies": {
    "lucide-react": "^0.460.0",
    "motion": "^12.0.0",
    "next": "15.0.0",
    "react": "19.0.0",
    "react-dom": "19.0.0"
  },
  "devDependencies": {
    "@types/node": "^20",
    "@types/react": "^19",
    "@types/react-dom": "^19",
    "postcss": "^8",
    "tailwindcss": "^3.4.1",
    "typescript": "^5"
  }
}
"""

VITE_PACKAGE_JSON = """{
  "name": "{name}",
  "version": "0.1.0",
  "private": true,
  "type": "module",
  "scripts": {
    "dev": "vite",
    "build": "tsc && vite build",
    "preview": "vite preview"
  },
  "dependencies": {
    "lucide-react": "^0.460.0",
    "motion": "^12.0.0",
    "react": "19.0.0",
    "react-dom": "19.0.0"
  },
  "devDependencies": {
    "@types/react": "^19",
    "@types/react-dom": "^19",
    "@vitejs/plugin-react": "^4.3.4",
    "autoprefixer": "^10.4.20",
    "postcss": "^8.4.49",
    "tailwindcss": "^3.4.17",
    "typescript": "^5.6.0",
    "vite": "^6.0.0"
  }
}
"""

VITE_CONFIG_TS = """import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

export default defineConfig({
  plugins: [react()],
  server: {
    proxy: {
      "/api": "http://localhost:8000"
    }
  }
});
"""

VITE_INDEX_HTML = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{title}</title>
</head>
<body class="min-h-screen antialiased">
  <div id="root"></div>
  <script type="module" src="/src/main.tsx"></script>
</body>
</html>
"""

VITE_MAIN_TSX = """import { StrictMode } from "react";
import { createRoot } from "react-dom/client";
import "./index.css";
import App from "./App";

createRoot(document.getElementById("root")!).render(
  <StrictMode>
    <App />
  </StrictMode>
);
"""

NEXTJS_TAILWIND_CONFIG = """import type { Config } from "tailwindcss";

const config: Config = {
  content: [
    "./pages/**/*.{js,ts,jsx,tsx,mdx}",
    "./components/**/*.{js,ts,jsx,tsx,mdx}",
    "./app/**/*.{js,ts,jsx,tsx,mdx}",
    "./src/**/*.{js,ts,jsx,tsx,mdx}",
  ],
  theme: {
    extend: {
      colors: {
        bg: "var(--bg)",
        surface: "var(--surface)",
        sunken: "var(--sunken)",
        line: "var(--line)",
        ink: "var(--text)",
        "ink-2": "var(--text-2)",
        "ink-3": "var(--text-3)",
        accent: "var(--accent)",
        "accent-ink": "var(--accent-ink)",
        ok: "var(--ok)",
        warn: "var(--warn)",
        bad: "var(--bad)",
      },
      borderRadius: {
        lg: "var(--r-lg)",
        md: "var(--r)",
        sm: "max(0px, calc(var(--r) - 2px))",
      },
      fontFamily: {
        sans: ["var(--font-ui)", "system-ui", "sans-serif"],
        mono: ["var(--font-num)", "ui-monospace", "monospace"],
      },
    },
  },
  plugins: [],
};
export default config;
"""

NEXTJS_GLOBALS_CSS = """@tailwind base;
@tailwind components;
@tailwind utilities;

/* PLACEHOLDER tokens aligned with maxilun-craft/references/tokens.md.
   maxilun-craft replaces values from the product Origin Brief before release. */
:root {
  color-scheme: dark;
  --font-ui: "IBM Plex Sans", system-ui, sans-serif;
  --font-num: "Commit Mono", ui-monospace, monospace;
  --bg: oklch(0.13 0.010 250);
  --surface: oklch(0.17 0.012 250);
  --sunken: oklch(0.10 0.008 250);
  --line: oklch(0.28 0.014 250);
  --text: oklch(0.95 0.005 250);
  --text-2: oklch(0.76 0.012 250);
  --text-3: oklch(0.62 0.012 250);
  --accent: oklch(0.72 0.16 165);
  --accent-ink: oklch(0.12 0.020 165);
  --accent-soft: oklch(0.24 0.045 165);
  --ok: oklch(0.74 0.16 155);
  --warn: oklch(0.80 0.16 75);
  --bad: oklch(0.66 0.20 25);
  --r: 6px;
  --r-lg: 10px;
}

@media (prefers-color-scheme: light) {
  :root[data-theme="auto"] {
    color-scheme: light;
    --bg: oklch(0.975 0.008 85);
    --surface: oklch(1.000 0.002 85);
    --sunken: oklch(0.940 0.010 85);
    --line: oklch(0.860 0.014 85);
    --text: oklch(0.19 0.012 75);
    --text-2: oklch(0.42 0.014 75);
    --text-3: oklch(0.56 0.010 75);
    --accent: oklch(0.48 0.15 165);
    --accent-ink: oklch(0.98 0.005 165);
    --accent-soft: oklch(0.93 0.03 165);
  }
}

body {
  background-color: var(--bg);
  color: var(--text);
  font-family: var(--font-ui);
  -webkit-font-smoothing: antialiased;
}

@media (prefers-reduced-motion: reduce) {
  *, ::before, ::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
    scroll-behavior: auto !important;
  }
}

:focus-visible {
  outline: 2px solid var(--accent);
  outline-offset: 2px;
}
"""

NEXTJS_LAYOUT = """import type { Metadata } from "next";
import { IBM_Plex_Sans, IBM_Plex_Mono } from "next/font/google";
import "./globals.css";

const plexSans = IBM_Plex_Sans({
  subsets: ["latin"],
  weight: ["400", "500", "600", "700"],
  variable: "--font-ui",
});

const plexMono = IBM_Plex_Mono({
  subsets: ["latin"],
  weight: ["400", "500", "600"],
  variable: "--font-num",
});

export const metadata: Metadata = {
  title: "{title}",
  description: "Precision domain operational workspace.",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en" className={`${plexSans.variable} ${plexMono.variable}`}>
      <body className="min-h-screen bg-bg text-ink antialiased selection:bg-accent/20 selection:text-accent">
        {children}
      </body>
    </html>
  );
}
"""

# --- MOTION PRIMITIVES ---

SLIDING_PILL_NAV = """"use client";

import * as React from "react";
import { LazyMotion, domMax, m, useReducedMotion } from "motion/react";

export interface TabItem {
  id: string;
  label: string;
}

export function SlidingPillNav({
  tabs,
  activeId,
  onChange,
}: {
  tabs: TabItem[];
  activeId: string;
  onChange: (id: string) => void;
}) {
  const reduced = useReducedMotion();
  return (
    <LazyMotion features={domMax} strict>
      <nav aria-label="View filter" className="inline-flex items-center gap-1 p-1 rounded-md bg-sunken border border-line">
        {tabs.map((tab) => {
          const isActive = tab.id === activeId;
          return (
            <button
              key={tab.id}
              type="button"
              onClick={() => onChange(tab.id)}
              className={`relative px-3 py-1.5 text-xs font-medium rounded-sm transition-colors duration-150 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-accent ${
                isActive ? "text-ink" : "text-ink-2 hover:text-ink"
              }`}
            >
              {isActive && (
                <m.span
                  layoutId="active-pill"
                  transition={reduced ? { duration: 0 } : { type: "spring", stiffness: 380, damping: 30 }}
                  className="absolute inset-0 rounded-sm bg-surface border border-line"
                />
              )}
              <span className="relative z-10">{tab.label}</span>
            </button>
          );
        })}
      </nav>
    </LazyMotion>
  );
}
"""

HOLD_TO_CONFIRM_BTN = """"use client";

import * as React from "react";

export function HoldToConfirmButton({
  onConfirm,
  label = "Hold to confirm",
  durationMs = 900,
}: {
  onConfirm: () => void;
  label?: string;
  durationMs?: number;
}) {
  const barRef = React.useRef<HTMLSpanElement>(null);
  const rafRef = React.useRef<number | null>(null);
  const holdingRef = React.useRef(false);
  const [pct, setPct] = React.useState(0);

  const cancelHold = React.useCallback(() => {
    holdingRef.current = false;
    if (rafRef.current !== null) {
      cancelAnimationFrame(rafRef.current);
      rafRef.current = null;
    }
    if (barRef.current) barRef.current.style.transform = "scaleX(0)";
    setPct(0);
  }, []);

  React.useEffect(() => () => cancelHold(), [cancelHold]);

  const startHold = React.useCallback(() => {
    if (holdingRef.current) return;
    holdingRef.current = true;
    const t0 = performance.now();
    const tick = (now: number) => {
      if (!holdingRef.current) return;
      const ratio = Math.min(1, (now - t0) / durationMs);
      if (barRef.current) barRef.current.style.transform = `scaleX(${ratio})`;
      const next = Math.round(ratio * 100);
      setPct((prev) => (next !== prev ? next : prev));
      if (ratio >= 1) {
        cancelHold();
        onConfirm();
        return;
      }
      rafRef.current = requestAnimationFrame(tick);
    };
    rafRef.current = requestAnimationFrame(tick);
  }, [cancelHold, durationMs, onConfirm]);

  return (
    <button
      type="button"
      role="progressbar"
      aria-label={label}
      aria-valuemin={0}
      aria-valuemax={100}
      aria-valuenow={pct}
      onPointerDown={(e) => {
        if (e.button !== 0 && e.pointerType === "mouse") return;
        startHold();
      }}
      onPointerUp={cancelHold}
      onPointerCancel={cancelHold}
      onPointerLeave={cancelHold}
      onKeyDown={(e) => {
        if ((e.key === " " || e.key === "Enter") && !e.repeat) {
          e.preventDefault();
          startHold();
        }
      }}
      onKeyUp={(e) => {
        if (e.key === " " || e.key === "Enter") cancelHold();
      }}
      className="relative overflow-hidden h-10 px-5 rounded-md bg-surface border border-line text-xs font-medium text-ink active:not(:disabled):scale-[0.97] transition-transform duration-150 motion-reduce:transition-none select-none focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-accent"
    >
      <span
        ref={barRef}
        aria-hidden="true"
        className="pointer-events-none absolute inset-0 bg-accent/20 origin-left transition-transform duration-150 ease-out motion-reduce:transition-none"
        style={{ transform: "scaleX(0)" }}
      />
      <span className="relative z-10 font-mono tabular-nums">{pct > 0 ? `Holding ${pct}%` : label}</span>
    </button>
  );
}
"""

WORKBENCH_CLIENT = """"use client";

import * as React from "react";
import { ArrowRight } from "lucide-react";
import { SlidingPillNav } from "./SlidingPillNav";
import { HoldToConfirmButton } from "./HoldToConfirmButton";
import type { Item } from "@/lib/data";

export function DashboardWorkbenchClient({
  rows,
  heading,
  sub,
  cols,
  cta1,
  cta2,
}: {
  rows: Item[];
  heading: string;
  sub: string;
  cols: string[];
  cta1: string;
  cta2: string;
}) {
  const [activeTab, setActiveTab] = React.useState("all");
  const [lastAction, setLastAction] = React.useState("Ready");

  const tabs = [
    { id: "all", label: "All Records" },
    { id: "verified", label: "Verified" },
    { id: "review", label: "Pending Review" },
  ];

  const visibleRows = activeTab === "review" ? rows.slice(0, 1) : rows;

  return (
    <>
      <div className="mt-8 flex flex-wrap items-center gap-4">
        <button
          type="button"
          onClick={() => setLastAction(`${cta1} triggered`)}
          className="h-11 px-6 rounded-md bg-accent text-accent-ink font-semibold text-sm flex items-center gap-2 hover:opacity-90 active:not(:disabled):scale-[0.97] transition-transform duration-150 ease-[cubic-bezier(0.16,1,0.3,1)]"
        >
          <span>{cta1}</span>
          <ArrowRight className="w-4 h-4" />
        </button>
        <HoldToConfirmButton onConfirm={() => setLastAction(`${cta2} confirmed`)} label={cta2} />
        <span className="text-xs font-mono text-ink-3" role="status">{lastAction}</span>
      </div>

      <section className="max-w-7xl mx-auto px-4 sm:px-6 py-10 w-full">
        <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4 mb-6">
          <div className="min-w-0">
            <h2 className="text-lg font-semibold tracking-tight text-ink text-balance">{heading}</h2>
            <p className="text-xs text-ink-2 mt-0.5">{sub}</p>
          </div>
          <SlidingPillNav tabs={tabs} activeId={activeTab} onChange={setActiveTab} />
        </div>

        <div className="rounded-lg border border-line bg-surface overflow-x-auto">
          <table className="w-full text-left text-sm">
            <thead className="bg-sunken border-b border-line text-xs text-ink-2">
              <tr>
                <th className="py-3 px-4 font-medium">{cols[0]}</th>
                <th className="py-3 px-4 font-medium">{cols[1]}</th>
                <th className="py-3 px-4 font-medium">{cols[2]}</th>
                <th className="py-3 px-4 font-medium text-right">{cols[3]}</th>
                <th className="py-3 px-4 font-medium text-right">{cols[4]}</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-line/60">
              {visibleRows.map((row) => (
                <tr key={row.id} className="hover:bg-sunken/60 transition-colors duration-150">
                  <td className="py-3 px-4 font-mono text-xs text-ink-2">{row.col1}</td>
                  <td className="py-3 px-4 font-medium text-ink">{row.col2}</td>
                  <td className="py-3 px-4 text-xs text-ink-2">{row.col3}</td>
                  <td className="py-3 px-4 text-xs font-mono tabular-nums text-right text-ink">
                    {row.col4.toLocaleString("en-US")}
                  </td>
                  <td className="py-3 px-4 text-right">
                    <span className="inline-flex items-center gap-1.5 text-xs font-mono text-ok">
                      <span className="w-1.5 h-1.5 rounded-full bg-ok" aria-hidden="true" />
                      {row.status}
                    </span>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </section>
    </>
  );
}
"""

# --- DOMAIN SPECIFICATIONS ---

DOMAINS = {
    "edtech": {
        "title": "EduCore Assessment Operations",
        "tag": "Academic Cycle 2026/2027 · Cohort Registry",
        "h1": "Assessment control and roster ledger in one workspace.",
        "desc": "Monitor active examination sessions, validate competency thresholds per cohort, and audit completion metrics in real time.",
        "cta1": "Open Proctor Console",
        "cta2": "Lock Session Token",
        "metric_label": "Enrolled Candidates",
        "metric_value": "15 Records",
        "table_heading": "Active Assessment Roster",
        "table_sub": "Verified candidate submissions and session status for the active window.",
        "cols": ["Candidate ID", "Full Name", "Cohort", "Score (%)", "Status"],
        "data_ts": """export interface Item { id: string; col1: string; col2: string; col3: string; col4: number; status: string; }
export const SEED_DATA: Item[] = [
  { id: "1", col1: "CAND-1001", col2: "Ahmad Fauzi", col3: "Cohort X-A", col4: 98.4, status: "Verified" },
  { id: "2", col1: "CAND-1002", col2: "Siti Rahma Nurhaliza", col3: "Cohort X-A", col4: 100.0, status: "Verified" },
  { id: "3", col1: "CAND-1003", col2: "Budi Santoso", col3: "Cohort X-B", col4: 94.2, status: "Verified" },
  { id: "4", col1: "CAND-1004", col2: "Dewi Lestari", col3: "Cohort XI-Sci-1", col4: 96.8, status: "Verified" },
  { id: "5", col1: "CAND-1005", col2: "Rizky Pratama", col3: "Cohort XI-Sci-2", col4: 91.5, status: "Verified" }
];"""
    },
    "saas": {
        "title": "Autonomous Systems Control Plane",
        "tag": "Cluster Telemetry · Region ap-southeast-3",
        "h1": "High-Throughput Operational Control Plane.",
        "desc": "Distributed workflow orchestration, real-time telemetry tracing, and deterministic policy verification across clusters.",
        "cta1": "Launch Workbench",
        "cta2": "Rotate Pool Key",
        "metric_label": "Active Nodes",
        "metric_value": "48 Workers",
        "table_heading": "Cluster Workspace Registry",
        "table_sub": "Live node status and p95 inference latency across active execution pools.",
        "cols": ["Worker ID", "Cluster Node", "Assigned Domain", "p95 Latency (ms)", "Health"],
        "data_ts": """export interface Item { id: string; col1: string; col2: string; col3: string; col4: number; status: string; }
export const SEED_DATA: Item[] = [
  { id: "1", col1: "node-01a", col2: "api-gateway-prod", col3: "Ingress / Edge", col4: 4.2, status: "Healthy" },
  { id: "2", col1: "node-02b", col2: "model-router-v3", col3: "Inference Stream", col4: 12.8, status: "Healthy" },
  { id: "3", col1: "node-03c", col2: "db-replica-sg", col3: "Data Outbox", col4: 2.1, status: "Healthy" },
  { id: "4", col1: "node-04d", col2: "agent-coordinator", col3: "Swarm Bus", col4: 8.5, status: "Healthy" }
];"""
    },
    "ledger": {
        "title": "Enterprise Settlement & Cashier Ledger",
        "tag": "Fiscal Year 2026 · Daily Clearing Cycle",
        "h1": "High-Density Financial Settlement Matrix.",
        "desc": "Double-entry transactional ledger, multi-channel payment reconciliation, and daily cashier balance journal.",
        "cta1": "Open Cashier Journal",
        "cta2": "Close Daily Batch",
        "metric_label": "Settled Today",
        "metric_value": "42,850,000 IDR",
        "table_heading": "Reconciled Transaction Journal",
        "table_sub": "Audited journal entries with cryptographic receipt verification.",
        "cols": ["Journal Ref", "Counterparty / Account", "Category", "Amount (IDR)", "Audit Status"],
        "data_ts": """export interface Item { id: string; col1: string; col2: string; col3: string; col4: number; status: string; }
export const SEED_DATA: Item[] = [
  { id: "1", col1: "JRN-8801", col2: "BCA Virtual Account", col3: "Tuition Settlement", col4: 1250000, status: "Settled" },
  { id: "2", col1: "JRN-8802", col2: "Mandiri Bill Payment", col3: "Assessment Fee", col4: 350000, status: "Settled" },
  { id: "3", col1: "JRN-8803", col2: "QRIS Dynamic POS", col3: "Terminal Clearing", col4: 45000, status: "Settled" },
  { id: "4", col1: "JRN-8804", col2: "BNI Direct Transfer", col3: "Lab Equipment", col4: 2500000, status: "Settled" }
];"""
    }
}


def generate_page_tsx(d: dict, client_import_prefix: str = "@/") -> str:
    cols_json = str(d["cols"]).replace("'", '"')
    template = """import { ShieldCheck } from "lucide-react";
import { DashboardWorkbenchClient } from "{PREFIX}components/ui/DashboardWorkbenchClient";
import { SEED_DATA } from "{PREFIX}lib/data";

export default function HomePage() {
  return (
    <main className="min-h-screen flex flex-col">
      <header className="border-b border-line bg-surface/90 sticky top-0 z-40">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 h-14 flex items-center justify-between gap-4">
          <div className="flex items-center gap-3 min-w-0">
            <span className="w-2 h-2 rounded-full bg-ok shrink-0" aria-hidden="true" />
            <span className="font-semibold text-sm tracking-tight truncate">{TITLE}</span>
            <span className="text-xs text-ink-2 font-mono px-2 py-0.5 rounded-sm bg-sunken border border-line shrink-0">v1.0</span>
          </div>
          <div className="hidden sm:flex items-center gap-3 text-xs text-ink-2 shrink-0">
            <span className="font-mono tabular-nums">{METRIC_LABEL}: {METRIC_VALUE}</span>
            <span className="text-ok font-medium">System nominal</span>
          </div>
        </div>
      </header>

      <section className="relative overflow-hidden border-b border-line bg-sunken/50 py-14 sm:py-16">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 grid grid-cols-1 lg:grid-cols-12 gap-10 items-start">
          <div className="lg:col-span-7 flex flex-col items-start text-left min-w-0">
            <p className="text-xs font-mono text-ink-3 mb-4">{TAG}</p>
            <h1 className="text-3xl sm:text-5xl font-semibold tracking-tight text-ink text-balance leading-[1.08]">
              {H1}
            </h1>
            <p className="mt-5 text-base text-ink-2 max-w-[60ch] text-pretty leading-relaxed">
              {DESC}
            </p>
          </div>

          <div className="lg:col-span-5 w-full min-w-0">
            <div className="rounded-lg border border-line bg-surface p-5">
              <div className="flex items-center justify-between pb-3 border-b border-line mb-3">
                <div className="flex items-center gap-2">
                  <ShieldCheck className="w-4 h-4 text-accent" aria-hidden="true" />
                  <span className="text-xs font-semibold text-ink">Operational telemetry</span>
                </div>
                <span className="text-xs font-mono text-ok">Active</span>
              </div>
              <div className="space-y-2.5">
                <div className="p-3 rounded-md bg-sunken border border-line flex items-center justify-between">
                  <span className="text-xs text-ink-2">Processing load</span>
                  <span className="text-xs font-mono tabular-nums text-ink">12.4% nominal</span>
                </div>
                <div className="p-3 rounded-md bg-sunken border border-line flex items-center justify-between">
                  <span className="text-xs text-ink-2">Integrity verification</span>
                  <span className="text-xs font-mono tabular-nums text-ok">100% verified</span>
                </div>
              </div>
            </div>
          </div>
        </div>

        <div className="max-w-7xl mx-auto px-4 sm:px-6">
          <DashboardWorkbenchClient
            rows={SEED_DATA}
            heading="{TABLE_HEADING}"
            sub="{TABLE_SUB}"
            cols={COLS_JSON}
            cta1="{CTA1}"
            cta2="{CTA2}"
          />
        </div>
      </section>
    </main>
  );
}
"""
    return (
        template.replace("{PREFIX}", client_import_prefix)
        .replace("{TITLE}", d["title"])
        .replace("{METRIC_LABEL}", d["metric_label"])
        .replace("{METRIC_VALUE}", d["metric_value"])
        .replace("{TAG}", d["tag"])
        .replace("{H1}", d["h1"])
        .replace("{DESC}", d["desc"])
        .replace("{CTA1}", d["cta1"])
        .replace("{CTA2}", d["cta2"])
        .replace("{TABLE_HEADING}", d["table_heading"])
        .replace("{TABLE_SUB}", d["table_sub"])
        .replace("COLS_JSON", cols_json)
    )


# --- PHP TEMPLATES ---

PHP_INDEX = """<?php
declare(strict_types=1);

header("Access-Control-Allow-Origin: *");
header("Access-Control-Allow-Methods: GET, POST, PUT, DELETE, OPTIONS");
header("Access-Control-Allow-Headers: Content-Type, Authorization");
header("Content-Type: application/json; charset=UTF-8");

if ($_SERVER['REQUEST_METHOD'] === 'OPTIONS') {
    http_response_code(204);
    exit;
}

require_once __DIR__ . '/config/db.php';

$path = parse_url($_SERVER['REQUEST_URI'], PHP_URL_PATH);
$path = preg_replace('#^/api#', '', $path);
$method = $_SERVER['REQUEST_METHOD'];

function jsonResponse(mixed $data, int $status = 200): void {
    http_response_code($status);
    echo json_encode(['status' => $status, 'data' => $data], JSON_UNESCAPED_UNICODE);
    exit;
}

if ($path === '/items' && $method === 'GET') {
    $db = getDB();
    $stmt = $db->query("SELECT * FROM items ORDER BY id ASC");
    jsonResponse($stmt->fetchAll(PDO::FETCH_ASSOC));
} elseif ($path === '/health' && $method === 'GET') {
    jsonResponse(['status' => 'operational', 'engine' => 'PHP 8+ WAL SQLite', 'p95_latency_ms' => 3.8]);
} else {
    jsonResponse(['error' => 'Endpoint not found'], 404);
}
"""

PHP_DB = """<?php
declare(strict_types=1);

function getDB(): PDO {
    static $pdo = null;
    if ($pdo === null) {
        $dbPath = __DIR__ . '/../database.sqlite';
        $pdo = new PDO("sqlite:" . $dbPath);
        $pdo->setAttribute(PDO::ATTR_ERRMODE, PDO::ERRMODE_EXCEPTION);
        $pdo->exec("PRAGMA journal_mode = WAL; PRAGMA busy_timeout = 5000;");
        $pdo->exec("
            CREATE TABLE IF NOT EXISTS items (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                code TEXT NOT NULL UNIQUE,
                name TEXT NOT NULL,
                category TEXT NOT NULL,
                metric REAL NOT NULL DEFAULT 0.0,
                status TEXT NOT NULL DEFAULT 'Active',
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP
            );
        ");
        $count = (int)$pdo->query("SELECT COUNT(*) FROM items")->fetchColumn();
        if ($count === 0) {
            $stmt = $pdo->prepare("INSERT INTO items (code, name, category, metric, status) VALUES (?, ?, ?, ?, ?)");
            $seeds = [
                ['REC-001', 'Alpha Operational Entity', 'Primary', 98.4, 'Verified'],
                ['REC-002', 'Beta Processing Node', 'Secondary', 100.0, 'Verified'],
                ['REC-003', 'Gamma Settlement Batch', 'Ledger', 94.2, 'Verified']
            ];
            foreach ($seeds as $s) {
                $stmt->execute($s);
            }
        }
    }
    return $pdo;
}
"""

# --- GAS TEMPLATES ---

GAS_CODE_GS = """function doGet(e) {
  return HtmlService.createTemplateFromFile('index')
    .evaluate()
    .setTitle('{title}')
    .addMetaTag('viewport', 'width=device-width, initial-scale=1')
    .setXFrameOptionsMode(HtmlService.XFrameOptionsMode.ALLOWALL);
}

function apiGetItems() {
  return {
    success: true,
    data: [
      { code: "REC-001", name: "Alpha Entity", category: "Core", metric: 98.4, status: "Active" },
      { code: "REC-002", name: "Beta Entity", category: "Auxiliary", metric: 100.0, status: "Active" },
      { code: "REC-003", name: "Gamma Entity", category: "Ledger", metric: 94.2, status: "Active" }
    ]
  };
}
"""

GAS_INDEX_HTML = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title}</title>
  <style>
    :root {
      color-scheme: dark;
      --bg: #111318;
      --surface: #1a1d24;
      --sunken: #0b0d11;
      --line: #2e3440;
      --text: #f3f4f6;
      --text-2: #a8b0be;
      --accent: #10b981;
      --r: 6px;
    }
    *, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }
    body { background: var(--bg); color: var(--text); font-family: system-ui, -apple-system, sans-serif; line-height: 1.5; }
    header { border-bottom: 1px solid var(--line); background: var(--surface); }
    .wrap { max-width: 1120px; margin: 0 auto; padding: 16px; }
    .hdr { display: flex; align-items: center; justify-content: space-between; gap: 12px; flex-wrap: wrap; }
    .hero { margin-top: 24px; padding: 24px; border: 1px solid var(--line); border-radius: var(--r); background: var(--surface); }
    .hero h1 { font-size: clamp(1.5rem, 3vw, 2.25rem); font-weight: 600; text-wrap: balance; margin: 8px 0; }
    .eyebrow { font: 12px ui-monospace, monospace; color: var(--text-2); }
    .card { margin-top: 20px; border: 1px solid var(--line); border-radius: var(--r); background: var(--surface); overflow-x: auto; }
    table { width: 100%; border-collapse: collapse; font-size: 13px; text-align: left; }
    th, td { padding: 12px 16px; border-bottom: 1px solid var(--line); }
    th { color: var(--text-2); background: var(--sunken); font-weight: 500; }
    .num { text-align: right; font-variant-numeric: tabular-nums; font-family: ui-monospace, monospace; }
    @media (prefers-reduced-motion: reduce) { *, ::before, ::after { transition: none !important; animation: none !important; } }
    :focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; }
  </style>
</head>
<body>
  <header>
    <div class="wrap hdr">
      <strong>{title}</strong>
      <span class="eyebrow">GAS WebApp · Spreadsheet Bound</span>
    </div>
  </header>
  <main class="wrap">
    <section class="hero">
      <p class="eyebrow">Operational Sync · Sheets Backend</p>
      <h1>{h1}</h1>
      <p style="color:var(--text-2);max-width:60ch">{desc}</p>
    </section>
    <section class="card">
      <div id="data-table" style="padding:14px;color:var(--text-2);font-size:13px">Loading records...</div>
    </section>
  </main>
  <script>
    function renderItems(items) {
      var rows = items.map(function(s) {
        return '<tr><td style="font-family:ui-monospace,monospace">' + s.code + '</td><td>' + s.name + '</td><td>' + s.category + '</td><td class="num">' + s.metric + '</td><td class="num" style="color:var(--accent)">' + s.status + '</td></tr>';
      }).join('');
      document.getElementById('data-table').innerHTML =
        '<table><thead><tr><th>Code</th><th>Entity</th><th>Category</th><th class="num">Metric</th><th class="num">Status</th></tr></thead><tbody>' + rows + '</tbody></table>';
    }
    if (typeof google !== 'undefined' && google.script && google.script.run) {
      google.script.run.withSuccessHandler(function(res) {
        if (res && res.success) renderItems(res.data);
      }).apiGetItems();
    } else {
      renderItems([
        { code: "REC-001", name: "Alpha Entity", category: "Core", metric: 98.4, status: "Verified" },
        { code: "REC-002", name: "Beta Entity", category: "Auxiliary", metric: 100.0, status: "Verified" },
        { code: "REC-003", name: "Gamma Entity", category: "Ledger", metric: 94.2, status: "Verified" }
      ]);
    }
  </script>
</body>
</html>
"""

GAS_LOCAL_PREVIEW = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Offline Preview Runner</title>
</head>
<body style="margin: 0; padding: 0; background: #111318;">
  <iframe title="GAS App Preview" src="index.html" style="display: block; width: 100%; height: 100vh; border: none;"></iframe>
</body>
</html>
"""

GAS_MANIFEST = """{
  "timeZone": "Asia/Jakarta",
  "dependencies": {},
  "exceptionLogging": "STACKDRIVER",
  "runtimeVersion": "V8",
  "webapp": {
    "executeAs": "USER_DEPLOYING",
    "access": "ANYONE"
  }
}
"""


def write_file(path: Path, content: str):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")


def scaffold_nextjs(target: Path, name: str, title: str, domain: str = "saas"):
    d = DOMAINS.get(domain, DOMAINS["saas"])
    display_title = title if title and title != "Workspace Platform" else d["title"]

    write_file(target / "package.json", NEXTJS_PACKAGE_JSON.replace("{name}", name))
    write_file(target / "tailwind.config.ts", NEXTJS_TAILWIND_CONFIG)
    write_file(target / "app" / "globals.css", NEXTJS_GLOBALS_CSS)
    write_file(target / "app" / "layout.tsx", NEXTJS_LAYOUT.replace("{title}", display_title))
    write_file(target / "app" / "page.tsx", generate_page_tsx(d, client_import_prefix="@/"))
    write_file(target / "lib" / "data.ts", d["data_ts"])
    write_file(target / "components" / "ui" / "SlidingPillNav.tsx", SLIDING_PILL_NAV)
    write_file(target / "components" / "ui" / "HoldToConfirmButton.tsx", HOLD_TO_CONFIRM_BTN)
    write_file(target / "components" / "ui" / "DashboardWorkbenchClient.tsx", WORKBENCH_CLIENT)


def scaffold_vite_php(target: Path, name: str, title: str, domain: str = "saas"):
    d = DOMAINS.get(domain, DOMAINS["saas"])
    display_title = title if title and title != "Workspace Platform" else d["title"]

    fe = target / "frontend"
    write_file(fe / "package.json", VITE_PACKAGE_JSON.replace("{name}", f"{name}-frontend"))
    write_file(fe / "vite.config.ts", VITE_CONFIG_TS)
    write_file(fe / "tailwind.config.ts", NEXTJS_TAILWIND_CONFIG)
    write_file(fe / "index.html", VITE_INDEX_HTML.replace("{title}", display_title))
    write_file(fe / "src" / "main.tsx", VITE_MAIN_TSX)
    app_tsx = generate_page_tsx(d, client_import_prefix="./").replace("@/lib/data", "../lib/data")
    write_file(fe / "src" / "App.tsx", app_tsx)
    write_file(fe / "src" / "index.css", NEXTJS_GLOBALS_CSS)
    write_file(fe / "src" / "lib" / "data.ts", d["data_ts"])
    write_file(fe / "src" / "components" / "ui" / "SlidingPillNav.tsx", SLIDING_PILL_NAV)
    write_file(fe / "src" / "components" / "ui" / "HoldToConfirmButton.tsx", HOLD_TO_CONFIRM_BTN)
    write_file(
        fe / "src" / "components" / "ui" / "DashboardWorkbenchClient.tsx",
        WORKBENCH_CLIENT.replace("@/lib/data", "../../lib/data"),
    )

    api = target / "api"
    write_file(api / "index.php", PHP_INDEX)
    write_file(api / "config" / "db.php", PHP_DB)


def scaffold_gas(target: Path, name: str, title: str, domain: str = "saas"):
    d = DOMAINS.get(domain, DOMAINS["saas"])
    display_title = title if title and title != "Workspace Platform" else d["title"]

    write_file(target / "Code.gs", GAS_CODE_GS.replace("{title}", display_title))
    write_file(
        target / "index.html",
        GAS_INDEX_HTML.replace("{title}", display_title).replace("{h1}", d["h1"]).replace("{desc}", d["desc"]),
    )
    write_file(target / "local_preview.html", GAS_LOCAL_PREVIEW)
    write_file(target / "appsscript.json", GAS_MANIFEST)


def main():
    parser = argparse.ArgumentParser(description="Maxilun Greenfield Project Scaffold Generator")
    parser.add_argument("target", nargs="?", default=".", help="Target project root directory")
    parser.add_argument("--stack", choices=["nextjs", "vite-php", "gas"], default="nextjs", help="Technology stack")
    parser.add_argument("--domain", choices=["edtech", "saas", "ledger"], default="saas", help="Domain archetype")
    parser.add_argument("--name", default="my-app", help="Project slug name")
    parser.add_argument("--title", default="Workspace Platform", help="Human-readable project title")
    args = parser.parse_args()

    target_dir = Path(args.target).resolve()
    target_dir.mkdir(parents=True, exist_ok=True)

    print(f"[maxilun-scaffold] Initializing '{args.name}' ({args.stack} | domain: {args.domain})...")

    if args.stack == "nextjs":
        scaffold_nextjs(target_dir, args.name, args.title, domain=args.domain)
    elif args.stack == "vite-php":
        scaffold_vite_php(target_dir, args.name, args.title, domain=args.domain)
    elif args.stack == "gas":
        scaffold_gas(target_dir, args.name, args.title, domain=args.domain)

    print(f"[maxilun-scaffold] Generated starter at: {target_dir}")
    print("\nNext Steps:")
    if args.stack == "nextjs":
        print(f"  cd {target_dir.name} && npm install && npm run dev")
    elif args.stack == "vite-php":
        print("  Terminal 1: php -S localhost:8000 -t api")
        print("  Terminal 2: cd frontend && npm install && npm run dev")
    elif args.stack == "gas":
        print("  1. Open local_preview.html to verify static layout offline")
        print("  2. Deploy Code.gs & index.html to script.google.com")
    print("\nDesign is NOT done: the placeholder token block and hero must be replaced from the Craft Brief.")
    print("  Run maxilun-craft next, then check pixels and scan:")
    print("  python <maxilun-craft>/scripts/render.py <page-or-url> --widths 320,360,768,1440 --json")
    print("  python <maxilun-craft>/scripts/slopscan.py <target-dir>")


if __name__ == "__main__":
    main()
