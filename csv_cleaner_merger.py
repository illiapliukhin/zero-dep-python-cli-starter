#!/usr/bin/env python3
"""
csv_cleaner_merger.py — Zero-dependency CSV Cleaner, Deduplicator & Merger
Cleans whitespace/BOM/empty rows across one or more CSV files, normalizes headers,
deduplicates by key column (or full row), and outputs a clean merged CSV + summary stats.

Python 3.8+ | Standard Library Only | Windows / macOS / Linux
"""

import argparse
import csv
import glob
import sys
from pathlib import Path
from typing import List, Optional, Tuple


def normalize_header(name: str) -> str:
    return "_".join(name.strip().lower().replace("-", " ").split())


def clean_and_merge(
    inputs: List[Path],
    output: Path,
    dedupe_key: Optional[str] = None,
    normalize_headers: bool = True,
    drop_empty_rows: bool = True,
) -> dict:
    if not inputs:
        raise ValueError("No input CSV files matched.")

    all_headers: List[str] = []
    rows_out: List[dict] = []
    seen_keys = set()
    stats = {
        "files_read": 0,
        "rows_in": 0,
        "empty_dropped": 0,
        "duplicates_dropped": 0,
        "rows_out": 0,
    }

    norm_key = normalize_header(dedupe_key) if (dedupe_key and normalize_headers) else dedupe_key

    for path in inputs:
        stats["files_read"] += 1
        with path.open("r", encoding="utf-8-sig", newline="") as f:
            reader = csv.DictReader(f)
            if not reader.fieldnames:
                continue
            raw_fields = list(reader.fieldnames)
            mapped_fields = [normalize_header(h) if normalize_headers else h.strip() for h in raw_fields]
            for mf in mapped_fields:
                if mf and mf not in all_headers:
                    all_headers.append(mf)

            for raw_row in reader:
                stats["rows_in"] += 1
                cleaned = {}
                for rf, mf in zip(raw_fields, mapped_fields):
                    if not mf:
                        continue
                    val = raw_row.get(rf, "")
                    cleaned[mf] = val.strip() if isinstance(val, str) else ""

                if drop_empty_rows and all(v == "" for v in cleaned.values()):
                    stats["empty_dropped"] += 1
                    continue

                if norm_key:
                    key_val: Tuple[str, ...] = (cleaned.get(norm_key, "").lower(),)
                else:
                    key_val = tuple(cleaned.get(h, "") for h in all_headers)

                if key_val in seen_keys:
                    stats["duplicates_dropped"] += 1
                    continue
                seen_keys.add(key_val)
                rows_out.append(cleaned)

    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=all_headers, extrasaction="ignore")
        writer.writeheader()
        for r in rows_out:
            writer.writerow({h: r.get(h, "") for h in all_headers})

    stats["rows_out"] = len(rows_out)
    stats["columns"] = all_headers
    return stats


def resolve_inputs(patterns: List[str]) -> List[Path]:
    found: List[Path] = []
    for pat in patterns:
        matches = sorted(glob.glob(pat))
        if matches:
            found.extend(Path(m) for m in matches if Path(m).is_file())
        else:
            p = Path(pat)
            if p.is_file():
                found.append(p)
    return found


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    parser = argparse.ArgumentParser(
        description="Clean, normalize, deduplicate, and merge one or more CSV files (zero dependencies)."
    )
    parser.add_argument("inputs", nargs="+", help="Input CSV file paths or glob patterns (e.g. data/*.csv)")
    parser.add_argument("-o", "--output", required=True, help="Output cleaned CSV path")
    parser.add_argument("--dedupe-by", dest="dedupe_key", help="Column name to deduplicate on (default: full row)")
    parser.add_argument("--keep-headers", action="store_true", help="Do not lowercase/snake_case header names")

    args = parser.parse_args()
    files = resolve_inputs(args.inputs)
    if not files:
        print("[ERROR] No matching input CSV files found.", file=sys.stderr)
        return 1

    stats = clean_and_merge(
        inputs=files,
        output=Path(args.output),
        dedupe_key=args.dedupe_key,
        normalize_headers=not args.keep_headers,
    )

    print(f"[OK] Merged {stats['files_read']} file(s) -> {args.output}")
    print(f"     Rows in: {stats['rows_in']} | Empty dropped: {stats['empty_dropped']} | Duplicates dropped: {stats['duplicates_dropped']} | Rows out: {stats['rows_out']}")
    print(f"     Columns ({len(stats['columns'])}): {', '.join(stats['columns'])}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
