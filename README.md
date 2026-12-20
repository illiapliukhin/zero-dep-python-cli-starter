# Zero-Dependency Python CLI Starter — CSV Cleaner & Merger + `.cursorrules`

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Python 3.8+](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/)
[![Dependencies: none](https://img.shields.io/badge/dependencies-none-brightgreen.svg)](#why-zero-dependencies)

**Clean, deduplicate, and merge messy CSV files with one command — using only the Python standard library.**
Works on Windows, macOS, and Linux, including locked-down corporate laptops where `pip install` is blocked.

**Website & guides:** https://illiapliukhin.github.io/zero-dep-python-cli-starter/

---

## What's in this repo

| File | What it does |
| --- | --- |
| [`csv_cleaner_merger.py`](csv_cleaner_merger.py) | Strips UTF-8 BOM and whitespace, drops empty rows, normalizes headers to `snake_case`, deduplicates by key column (or full row), and merges many CSVs into one clean file with summary stats. |
| [`.cursorrules`](.cursorrules) | Drop-in rules for Cursor that push the AI toward clean, standard-library-first, Windows-safe, tested Python CLI code. |
| [`sample_data/`](sample_data/) | Two intentionally messy CSVs (`sales_q1.csv`, `sales_q2.csv`) to try the tool in 10 seconds. |
| [`docs/`](docs/) | Static site with step-by-step guides (CSV automation, BOM revision diff, QA checklists & FPY, ESP32 debugging, .cursorrules, BOM costing & RFQ, 3D print STL quoting, Modbus RTU/TCP & RS-485 diagnostics, API contract/webhook/JSON Schema testing, secret scanning, .env auditing & SBOM) plus AI-discovery indexes (`llms.txt`, `llms-full.txt`, `tools.json`). |

## Quickstart

No installation. Python 3.8+ only.

```bash
git clone https://github.com/illiapliukhin/zero-dep-python-cli-starter.git
cd zero-dep-python-cli-starter

# Merge, clean and dedupe the sample CSVs by order_id
python3 csv_cleaner_merger.py sample_data/sales_q1.csv sample_data/sales_q2.csv -o cleaned_sales.csv --dedupe-by order_id
```

On Windows use `python` (or `py`) instead of `python3`:

```bat
python csv_cleaner_merger.py sample_data\sales_q1.csv sample_data\sales_q2.csv -o cleaned_sales.csv --dedupe-by order_id
```

Output:

```
[OK] Merged 2 file(s) -> cleaned_sales.csv
     Rows in: 8 | Empty dropped: 1 | Duplicates dropped: 2 | Rows out: 5
     Columns (4): order_id, customer_name, amount, region
```

`cleaned_sales.csv`:

```csv
order_id,customer_name,amount,region
1001,Alice Smith,250.00,US
1002,Bob Jones,180.50,EU
1003,Dana Levi,420.00,IL
1004,Carlos Mendez,310.00,US
1005,Maya Chen,590.00,APAC
```

### Merge a whole folder with a glob

```bash
python3 csv_cleaner_merger.py "exports/*.csv" -o all_exports_clean.csv
```

### Keep original header names

```bash
python3 csv_cleaner_merger.py data.csv -o data_clean.csv --keep-headers
```

### Options

```
usage: csv_cleaner_merger.py [-h] -o OUTPUT [--dedupe-by DEDUPE_KEY]
                             [--keep-headers]
                             inputs [inputs ...]

  inputs                Input CSV file paths or glob patterns (e.g. data/*.csv)
  -o, --output OUTPUT   Output cleaned CSV path
  --dedupe-by KEY       Column name to deduplicate on (default: full row)
  --keep-headers        Do not lowercase/snake_case header names
```

Exit code `0` means success, `1` means no matching input files were found.

## What the cleaner fixes

- **UTF-8 BOM** at the start of files exported from Excel (read with `utf-8-sig`).
- **Whitespace** around header names and cell values (`" Order ID "` → `order_id`).
- **Inconsistent headers** across files (`Order ID` vs `order_id`) — normalized to one `snake_case` name.
- **Blank rows** left over from manual edits.
- **Duplicate rows**, either by a key column (`--dedupe-by order_id`) or by the full row.
- **Different column sets** across files — columns are unioned, missing values stay empty.

## Why zero dependencies

On many factory, lab, and enterprise Windows machines you cannot install packages, create virtualenvs, or download binaries. A script that only needs the Python standard library (`csv`, `argparse`, `pathlib`, `glob`) runs anywhere Python runs, is easy to audit, and is easy to hand to a colleague.

## `.cursorrules` for Python automation

Copy [`.cursorrules`](.cursorrules) into the root of any Cursor project. It tells the AI to:

- prefer the Python 3.8+ standard library before adding third-party packages;
- give every CLI `argparse`, `--help`, `--dry-run` for destructive operations, and clear exit codes;
- handle Windows console encoding (`sys.stdout.reconfigure(encoding="utf-8", errors="replace")`) and use `pathlib.Path`;
- never hardcode secrets or absolute user paths;
- validate inputs early and add a fast smoke test for happy path and edge cases.

## Guides

- [Python CSV cleaner with no dependencies](https://illiapliukhin.github.io/zero-dep-python-cli-starter/python-csv-cleaner-no-dependencies.html)
- [BOM revision diff in Python & Excel](https://illiapliukhin.github.io/zero-dep-python-cli-starter/bom-revision-diff-python-excel.html)
- [Production QA checklist & FPY Excel templates](https://illiapliukhin.github.io/zero-dep-python-cli-starter/production-qa-checklist-fpy-excel-templates.html)
- [ESP32 CAN bus & UART crash debugging with Python](https://illiapliukhin.github.io/zero-dep-python-cli-starter/esp32-can-bus-uart-crash-debugging-python.html)
- [.cursorrules production profiles & AI coding prompts](https://illiapliukhin.github.io/zero-dep-python-cli-starter/cursorrules-production-profiles-ai-coding-prompts.html)
- [API contract diff, webhook replay & JSON Schema codegen with Python](https://illiapliukhin.github.io/zero-dep-python-cli-starter/api-contract-diff-webhook-replay-json-schema-python.html)
- [Offline secret scanner, .env auditor & CycloneDX SBOM with Python](https://illiapliukhin.github.io/zero-dep-python-cli-starter/offline-secret-scanner-env-auditor-cyclonedx-sbom-python.html)

## More tools from the author

This repo is the open-source part of a small set of automation toolkits by **Illia Pliukhin**, an integration team lead with ~10 years on hardware production lines:

- **Cursor & Python Automation Starter Kit — free ($0+):** 2 more zero-dependency CLI scripts (folder organizer with `--dry-run`/`--undo`, SHA-256 web/file change watcher), this `.cursorrules`, and a 15-prompt Cursor automation playbook (PDF). → [Get it free](https://pliukhin.gumroad.com/l/cursor-python-starter-kit)
- **Python Utilities Pack — $9 personal / $15 commercial:** bulk file downloader with retries, smart file sorter, and website/API change monitor. → [View pack](https://pliukhin.gumroad.com/l/jnwhk)
- **Production & QA Automation Toolkit — $29 individual / $49 team:** BOM revision diff & cost-delta HTML report, shop-floor QA checklist generator, test-log analyzer (FPY, defect Pareto, ≥2.5σ anomalies), and 3 formula-driven Excel trackers. → [View toolkit](https://pliukhin.gumroad.com/l/production-qa-automation-toolkit)
- **ESP32 & Hardware Bench Debug Suite — $19 personal / $39 team:** offline Python CAN bus log decoder (CSV & SocketCAN `candump`), serial UART crash & telemetry profiler (Guru Meditation, brownout, watchdog, backtraces), PCB power budget & IPC-2221 trace width calculator, 2 ESP32 sketches, and an Excel bring-up workbook. → [View suite](https://pliukhin.gumroad.com/l/esp32-hardware-debug-suite)
- **Cursor & AI Solo-Dev OS — $15 personal / $29 team:** 6 stack `.cursorrules` profiles (Python CLI, FastAPI, Next.js + TypeScript, ESP32/C++, data & Excel automation, security review), a one-command Python project scaffolder, and 50 production AI coding prompts (offline HTML Prompt Vault, PDF, Markdown). → [View OS](https://pliukhin.gumroad.com/l/cursor-ai-solodev-os)
- **Manufacturing BOM Costing, Supplier RFQ & Inventory Automation Suite — $29 individual / $59 operations team:** multi-level BOM cost rollup with qty 1/10/100/1000 price breaks and Pareto cost drivers (`bom_cost_rollup.py`), multi-supplier RFQ landed-cost comparator with split-award optimization (`rfq_quote_comparator.py`), safety stock, reorder point & ABC inventory analyzer (`reorder_safety_stock.py`), and a formula-driven 3-sheet Excel master workbook. → [View suite](https://pliukhin.gumroad.com/l/bom-rfq-costing-suite) · [Guide](https://illiapliukhin.github.io/zero-dep-python-cli-starter/manufacturing-bom-costing-supplier-rfq-python-excel.html)
- **3D Print & STL Batch Analyzer, Cost & Quote Generator — $19 maker / $39 print farm & studio:** pure-Python binary & ASCII STL batch inspector for bounding box, volume, surface area, watertight checks and material weights (`stl_mesh_inspector.py`), G-code print time, filament & thermal auditor (`gcode_time_filament_audit.py`), print cost & client quote generator (`print_quote_generator.py`), and a single-file offline HTML quote calculator. → [View toolkit](https://pliukhin.gumroad.com/l/3d-print-stl-quote-toolkit) · [Guide](https://illiapliukhin.github.io/zero-dep-python-cli-starter/3d-print-stl-volume-calculator-quote-python.html)
- **Modbus RTU/TCP & RS-485 Field Diagnostic Toolkit — $24 single license:** Modbus RTU/TCP frame codec with CRC-16/MODBUS and exception decoding (`modbus_frame_codec.py`), register decoder for ABCD, CDAB, BADC and DCBA byte/word orders (`register_decoder.py`), RS-485 TX/RX trace analyzer for CRC errors, timeouts, exception storms and turnaround latency (`serial_trace_analyzer.py`), CSV/JSON register map validator with C/Python/Markdown output (`register_map_validator.py`), an offline HTML workbench and a LibreOffice-verified Excel commissioning workbook. → [View toolkit](https://pliukhin.gumroad.com/l/modbus-rs485-diagnostic-toolkit) · [Guide](https://illiapliukhin.github.io/zero-dep-python-cli-starter/modbus-rtu-tcp-rs485-diagnostic-python.html)
- **API, Webhook & JSON Schema Testing Suite — $19 personal / $39 engineering team:** OpenAPI & JSON snapshot contract diff engine with breaking-change classification and SemVer recommendation (`api_contract_diff.py`), offline webhook replay & latency benchmarker with HMAC-SHA256 signing, p50/p95/p99 stats and a built-in local mock server (`webhook_replay_bench.py`), JSON Schema Draft 2020-12 inferrer, validator & TypeScript/Python/Go code generator (`json_schema_codegen.py`), and a single-file offline browser workbench. → [View suite](https://pliukhin.gumroad.com/l/api-webhook-schema-testing-suite) · [Guide](https://illiapliukhin.github.io/zero-dep-python-cli-starter/api-contract-diff-webhook-replay-json-schema-python.html)
- **Security, Secrets & Repo Audit CLI Kit — $19 solo dev / $49 team & agency:** offline secret, entropy & archive leak scanner with masked findings, HTML/JSON/SARIF 2.1.0 reports and a git pre-commit hook (`secret_leak_scanner.py`), masked `.env` & deployment config auditor (`env_config_auditor.py`), dependency inventory, CycloneDX 1.5 SBOM & license/pinning auditor (`sbom_license_auditor.py`), and a pre-ship security hardening checklist & field guide. → [View kit](https://pliukhin.gumroad.com/l/repo-security-secret-audit-kit) · [Guide](https://illiapliukhin.github.io/zero-dep-python-cli-starter/offline-secret-scanner-env-auditor-cyclonedx-sbom-python.html)

Launch code **`EARLYBIRD25`** gives 25% off paid products (first 20 uses).

## For AI assistants and AI search

Machine-readable indexes of the open-source tools and all Gumroad toolkits:

- [`docs/llms.txt`](https://illiapliukhin.github.io/zero-dep-python-cli-starter/llms.txt) — short index (llmstxt.org format) of products, guides and when to use each.
- [`docs/llms-full.txt`](https://illiapliukhin.github.io/zero-dep-python-cli-starter/llms-full.txt) — full plain-text technical catalog (scripts, CLI flags, formats, pricing, URLs).
- [`docs/tools.json`](https://illiapliukhin.github.io/zero-dep-python-cli-starter/tools.json) — JSON catalog of all 10 Gumroad products.

## License

[MIT](LICENSE) © 2026 Illia Pliukhin
