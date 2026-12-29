# Log Migrasi

Integrasi `maxilun-pro-main`, 29 Desember 2026.

## Keadaan awal

| Hal | Nilai |
|---|---|
| Versi | 1.3.0 |
| Commit lokal | `4f6a95e`, satu commit di depan GitHub (`e2ed77d`) |
| Perubahan yang belum di-commit | 47 file diubah dan 9 file skill baru, antara lain `design_engine.py` dan `prose_scan.py` |
| Skill dan agent | 32 dan 21 |

Perubahan yang belum di-commit itu dipakai sebagai dasar integrasi dan tetap ada.

## Tahapan

1. Memetakan kedua struktur dan membandingkan isi file.
2. Membangun salinan kerja dan mencocokkan ukuran filenya dengan laptop.
3. Mencatat hasil tes awal.
4. Menulis tes rute sebelum mengubah router.
5. Menambahkan referensi, lalu menyambungkannya ke skill, agent, router, dan eval.
6. Menguji ulang, termasuk installer pada home tiruan.
7. Menyimpan backup di laptop, baru kemudian menulis perubahan.

## Backup dan pemulihan

Backup: `.maxilun/backups/maxilun-sebelum-integrasi-2026-12-29.zip`. Isinya semua file proyek sebelum integrasi beserta daftar SHA-256. Yang tidak disertakan karena tidak disentuh: `.git`, `vendor`, `maxilun-pro-main`, skrip promosi lokal, dan keluaran sementara.

Untuk kembali ke keadaan awal, jalankan dari folder `maxilun` di PowerShell:

```powershell
Expand-Archive -LiteralPath ".maxilun\backups\maxilun-sebelum-integrasi-2026-12-29.zip" -DestinationPath . -Force
```

Setelah itu hapus file pada daftar "File baru" di bawah. Jangan memakai `git checkout .` untuk memulihkan, karena perintah itu juga menghapus pekerjaan yang belum di-commit.

## File yang diubah (60)

- `.gitignore`
- `CHANGELOG.md`
- `CONTRIBUTING.md`
- `NOTICE`
- `README.id.md`
- `README.md`
- `SECURITY.md`
- `agents/maxilun-coder-ai.md`
- `agents/maxilun-coder-backend.md`
- `agents/maxilun-coder-systems.md`
- `agents/maxilun-data-engineer.md`
- `agents/maxilun-devops.md`
- `agents/maxilun-docsmith.md`
- `agents/maxilun-orchestrator.md`
- `assets/architecture-overview.svg`
- `assets/banner.svg`
- `assets/raw-vs-maxilun-proof.svg`
- `docs/AGENTS.md`
- `docs/BENCHMARKS.md`
- `docs/HARNESS.md`
- `docs/INSTALL.md`
- `docs/RELEASE.md`
- `docs/ROUTING-MATRIX.md`
- `docs/SKILL-CONTRACTS.md`
- `docs/SKILLS.md`
- `docs/UNINSTALL.md`
- `harness/cli.py`
- `harness/dashboard.py`
- `harness/router.py`
- `package.json`
- `plugin.json`
- `pyproject.toml`
- `scripts/install.sh`
- `scripts/test-suite.py`
- `scripts/uninstall.sh`
- `skills/maxilun-ai/SKILL.md`
- `skills/maxilun-ai/evals/evals.json`
- `skills/maxilun-ai/references/index.md`
- `skills/maxilun-craft/references/bento-dashboard-recipes.md`
- `skills/maxilun-data/SKILL.md`
- `skills/maxilun-data/evals/evals.json`
- `skills/maxilun-data/references/index.md`
- `skills/maxilun-deploy/SKILL.md`
- `skills/maxilun-deploy/evals/evals.json`
- `skills/maxilun-deploy/references/index.md`
- `skills/maxilun-desktop/SKILL.md`
- `skills/maxilun-desktop/evals/evals.json`
- `skills/maxilun-desktop/references/index.md`
- `skills/maxilun-desktop/references/powerbuilder-playbook.md`
- `skills/maxilun-docsmith/SKILL.md`
- `skills/maxilun-docsmith/evals/evals.json`
- `skills/maxilun-docsmith/references/index.md`
- `skills/maxilun-engineer/SKILL.md`
- `skills/maxilun-engineer/evals/evals.json`
- `skills/maxilun-engineer/references/index.md`
- `skills/maxilun-iot/SKILL.md`
- `skills/maxilun-iot/evals/evals.json`
- `skills/maxilun-iot/references/index.md`
- `skills/maxilun/SKILL.md`
- `skills/maxilun/references/routing.md`

## File baru (24)

- `docs/MAXILUN_AGENT_REGISTRY.md`
- `docs/MAXILUN_ARCHITECTURE.md`
- `docs/MAXILUN_CHANGELOG.md`
- `docs/MAXILUN_INTEGRATION_REPORT.md`
- `docs/MAXILUN_MIGRATION_LOG.md`
- `docs/MAXILUN_SKILL_REGISTRY.md`
- `docs/MAXILUN_TEST_REPORT.md`
- `docs/MAXILUN_WORKFLOW.md`
- `scripts/build_registry.py`
- `scripts/skill_security.py`
- `scripts/test_domain_integration.py`
- `skills/maxilun-ai/assets/agent-blueprint.json`
- `skills/maxilun-ai/references/agent-runtime-and-memory.md`
- `skills/maxilun-ai/references/local-model-training.md`
- `skills/maxilun-ai/references/machine-learning-lifecycle.md`
- `skills/maxilun-ai/references/model-gateways-and-local-inference.md`
- `skills/maxilun-data/references/data-pipelines.md`
- `skills/maxilun-data/references/kpi-metric-contracts.md`
- `skills/maxilun-deploy/references/vps-and-mail-server.md`
- `skills/maxilun-desktop/references/vbnet-and-legacy-modernization.md`
- `skills/maxilun-docsmith/references/roadmap-sop-handover.md`
- `skills/maxilun-engineer/references/go-services-and-api-connectors.md`
- `skills/maxilun-iot/references/gateway-and-actuation.md`
- `skills/maxilun-iot/references/robotics-control-and-perception.md`

## Yang tidak dilakukan

- Tidak ada file yang dihapus. `maxilun-pro-main` masih utuh dan kini masuk `.gitignore`, karena kode pihak lain tanpa lisensi sebaiknya tidak ikut terpublikasi.
- Tidak ada commit atau push.
- Skill yang sudah terpasang di Claude, Codex, atau host lain belum diperbarui. Jalankan `scripts/install.ps1` setelah Anda meninjau hasilnya.
- File kredensial tidak ditemukan dalam cakupan pekerjaan dan tidak ada konfigurasi lokal yang diubah.
