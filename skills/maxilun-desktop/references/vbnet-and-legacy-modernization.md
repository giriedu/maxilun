# VB.NET Desktop & Legacy Modernization

Section 1 is for keeping a VB.NET application healthy. Sections 2 to 5 are for moving VB.NET, PowerBuilder, or similar systems to something newer. PowerBuilder detail is in `powerbuilder-playbook.md`; Rust rewrites in `rust-systems-migration.md`.

---

## 1. VB.NET (WinForms, WPF)

Read the solution, `TargetFramework`, platform target (x86, x64, AnyCPU), and assembly references first. .NET Framework and modern .NET differ in libraries, configuration, and deployment. Keep the language: do not convert to C# unless asked.

- **UI thread**: no HTTP, slow query, or serial read in an event handler. Use `Async`/`Await` where the framework supports it, otherwise a worker plus `Control.Invoke`. `Async Sub` is for event handlers only, because its exceptions cannot be awaited. `Application.DoEvents` invites re-entry; do not use it as a fix.
- **Double clicks**: disable the command while it runs and restore it in `Finally`.
- **Designer files**: leave `*.Designer.vb` and `.resx` to the designer. Logic goes in the other half of the partial class.
- **Conversions**: with `Option Strict Off`, convert explicitly in code you touch. Do not switch the whole project as a side effect.
- **Values**: money is `Decimal`. `DBNull.Value`, `Nothing`, `""`, and `0` are four different things.
- **Resources**: wrap connections, commands, readers, streams, and ports in `Using`. One connection per operation; pooling makes this cheap.
- **SQL**: parameters always, and an explicit transaction around a multi-table save.
- **Drivers and COM**: the process bitness must match the ODBC driver, OCX, or COM server. "Provider not registered" is usually this.
- **TLS**: older .NET Framework targets may not offer current TLS by default. Check the target and the operating system before changing code, and never disable certificate validation.

Check: build with the project's own MSBuild, run the changed form, close it while work is in progress, and look for a process that stays alive.

## 2. Decide How Much to Move

| Situation | Choice |
|---|---|
| Works, but needs one modern integration | Adapter service (`../../maxilun-engineer/references/go-services-and-api-connectors.md`) |
| Business rules are needed elsewhere | Extract those rules into a service, module by module |
| Runtime or vendor support is ending | Staged migration |
| "The code is old" and nothing else | Leave it, and say so |

A full rewrite needs a stated reason that staged replacement cannot meet.

## 3. Capture Present Behaviour

Rules hide in button events, DataWindow expressions and validation, stored procedures, triggers, scheduled jobs, and report formulas. Before changing anything, collect real and redacted examples: inputs, stored rows, printed output, and important errors. These are the reference the new system is compared with.

Watch for differences that look like small bugs later: rounding mode, null handling, code page against Unicode, date and time zone, identity generation, sort order, and record locking.

Compiled files are not source. Export PowerBuilder objects from the IDE. An automatic converter's output is a draft until it builds and matches the examples.

## 4. Move in Slices

1. Pick one module a user can accept on its own, for example one transaction type.
2. Name **one writer** for each table during each phase. If both must write, define how a half-finished pair is detected, repaired, and finally switched off.
3. Keep the old program running against the changed database: add columns, do not rename them (`../../maxilun-data/references/zero-downtime-migrations.md`).
4. Run both on the same inputs and list every difference. Intended differences go to the user for a decision.
5. Agree beforehand on the cutover date, the observation period, and what triggers a return. Going back must account for rows the new system has already written.

Reports count as features: check page breaks, paper size, barcodes, totals, and the printers in use.

Module boundaries and the overall strategy are reviewed with `../../maxilun-architect/references/migration-operations-playbook.md`.

## 5. Report

Separate four states for each module: converted, builds, matches the examples, accepted by users. List what could not be tested because an IDE, driver, database, or printer was missing.
