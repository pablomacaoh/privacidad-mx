#!/usr/bin/env python3
"""Compile and validate catalog/*.md tables into deterministic catalog.json outputs."""

from __future__ import annotations

import argparse
from collections import Counter
import json
from pathlib import Path
import re
import sys
from typing import Any

ROOT = Path(__file__).resolve().parent.parent

REQUIRED_COLUMNS = [
    "id",
    "name",
    "tier",
    "sector",
    "country_scope",
    "privacy_notice_url",
    "opt_out_method",
    "opt_out_url",
    "arco_email",
    "requires_official_id",
    "secondary_opt_out_notes",
    "last_verified",
]

TIER_FILES = [
    "tier0-registros.md",
    "brokers-globales.md",
    "agregadores-mx.md",
    "controladores-mx.md",
]

SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
DATE_RE = re.compile(r"^[0-9]{4}-[0-9]{2}-[0-9]{2}$")
URL_RE = re.compile(r"^https?://\S+$")
EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def _split_row(line: str) -> list[str]:
    stripped = line.strip()
    if stripped.startswith("|"):
        stripped = stripped[1:]
    if stripped.endswith("|"):
        stripped = stripped[:-1]
    return [cell.strip() for cell in stripped.split("|")]


def _parse_bool(raw: str, source_name: str, row_id: str) -> bool:
    lowered = raw.strip().lower()
    if lowered == "true":
        return True
    if lowered == "false":
        return False
    raise ValueError(f"{source_name} ({row_id}): requires_official_id must be true or false, got {raw!r}")


def parse_markdown_table(text: str, source_name: str = "<memory>") -> list[dict[str, Any]]:
    """Extract structured catalog rows from Markdown tables."""
    lines = text.splitlines()
    entries: list[dict[str, Any]] = []
    headers: list[str] | None = None
    in_table = False

    for line_no, raw_line in enumerate(lines, start=1):
        stripped = raw_line.strip()
        if not stripped.startswith("|"):
            headers = None
            in_table = False
            continue

        cells = _split_row(stripped)
        if not in_table:
            if cells == REQUIRED_COLUMNS:
                headers = cells
                in_table = True
            continue

        # Skip separator row (---)
        if all(set(cell.replace(" ", "")) <= {"-", ":"} and "-" in cell for cell in cells):
            continue

        if headers is None:
            continue
        if len(cells) != len(headers):
            raise ValueError(
                f"{source_name}:{line_no}: expected {len(headers)} columns, got {len(cells)}"
            )

        raw_row = dict(zip(headers, cells))
        row_id = raw_row["id"]
        entry: dict[str, Any] = {
            "id": row_id,
            "name": raw_row["name"],
            "tier": raw_row["tier"],
            "sector": raw_row["sector"],
            "country_scope": raw_row["country_scope"],
            "privacy_notice_url": raw_row["privacy_notice_url"],
            "opt_out_method": raw_row["opt_out_method"],
            "opt_out_url": raw_row["opt_out_url"],
            "arco_email": raw_row["arco_email"],
            "requires_official_id": _parse_bool(raw_row["requires_official_id"], source_name, row_id),
            "secondary_opt_out_notes": raw_row["secondary_opt_out_notes"],
            "last_verified": raw_row["last_verified"],
        }
        entries.append(entry)

    return entries


def build_payload(entries: list[dict[str, Any]]) -> dict[str, Any]:
    """Assemble deterministic catalog payload from parsed entries."""
    tier_counts = Counter(e["tier"] for e in entries)
    max_verified = max((e["last_verified"] for e in entries), default="1970-01-01")
    counts = {
        "total": len(entries),
        "tier0_registry": tier_counts.get("tier0_registry", 0),
        "global_b2b": tier_counts.get("global_b2b", 0),
        "mx_aggregator": tier_counts.get("mx_aggregator", 0),
        "mx_controller": tier_counts.get("mx_controller", 0),
    }
    return {
        "version": "1.0.0",
        "generated_at": max_verified,
        "counts": counts,
        "entries": entries,
    }


def validate_catalog_payload(payload: dict[str, Any], schema: dict[str, Any]) -> None:
    """Validate payload against catalog/schema.json and domain invariants."""
    item_props = schema["properties"]["entries"]["items"]["properties"]
    valid_tiers = set(item_props["tier"]["enum"])
    valid_sectors = set(item_props["sector"]["enum"])
    valid_scopes = set(item_props["country_scope"]["enum"])
    valid_methods = set(item_props["opt_out_method"]["enum"])

    seen_ids: set[str] = set()
    for entry in payload["entries"]:
        eid = entry["id"]
        if eid in seen_ids:
            raise ValueError(f"Duplicate catalog id: {eid}")
        seen_ids.add(eid)

        if not SLUG_RE.match(eid):
            raise ValueError(f"Invalid slug id: {eid}")
        if not entry["name"]:
            raise ValueError(f"Empty name for id: {eid}")
        if entry["tier"] not in valid_tiers:
            raise ValueError(f"Invalid tier {entry['tier']!r} for id: {eid}")
        if entry["sector"] not in valid_sectors:
            raise ValueError(f"Invalid sector {entry['sector']!r} for id: {eid}")
        if entry["country_scope"] not in valid_scopes:
            raise ValueError(f"Invalid country_scope {entry['country_scope']!r} for id: {eid}")
        if entry["opt_out_method"] not in valid_methods:
            raise ValueError(f"Invalid opt_out_method {entry['opt_out_method']!r} for id: {eid}")
        if not URL_RE.match(entry["privacy_notice_url"]):
            raise ValueError(f"Invalid privacy_notice_url for {eid}: {entry['privacy_notice_url']!r}")
        if entry["opt_out_url"] and not URL_RE.match(entry["opt_out_url"]):
            raise ValueError(f"Invalid opt_out_url for {eid}: {entry['opt_out_url']!r}")
        if entry["arco_email"] and not EMAIL_RE.match(entry["arco_email"]):
            raise ValueError(f"Invalid arco_email for {eid}: {entry['arco_email']!r}")
        if not DATE_RE.match(entry["last_verified"]):
            raise ValueError(f"Invalid last_verified date for {eid}: {entry['last_verified']!r}")
        if not isinstance(entry["requires_official_id"], bool):
            raise ValueError(f"requires_official_id must be bool for {eid}")

    try:
        import jsonschema  # type: ignore

        jsonschema.validate(instance=payload, schema=schema)
    except ImportError:
        pass
    except Exception as exc:
        raise ValueError(f"JSON schema validation failed: {exc}") from exc


def compile_catalog(
    catalog_dir: Path,
    output_paths: list[Path],
    check_only: bool = False,
) -> dict[str, Any]:
    """Read catalog/*.md files, validate, and write or check catalog.json outputs."""
    schema_path = catalog_dir / "schema.json"
    schema = json.loads(schema_path.read_text(encoding="utf-8"))

    md_files: list[Path] = []
    for name in TIER_FILES:
        candidate = catalog_dir / name
        if candidate.exists():
            md_files.append(candidate)
    # Also include any additional markdown files not in TIER_FILES in sorted order
    known = set(TIER_FILES)
    for extra in sorted(catalog_dir.glob("*.md")):
        if extra.name not in known:
            md_files.append(extra)

    entries: list[dict[str, Any]] = []
    for md_path in md_files:
        entries.extend(parse_markdown_table(md_path.read_text(encoding="utf-8"), source_name=md_path.name))

    payload = build_payload(entries)
    validate_catalog_payload(payload, schema=schema)
    rendered = json.dumps(payload, indent=2, ensure_ascii=False) + "\n"

    if check_only:
        for out_path in output_paths:
            if not out_path.exists():
                raise RuntimeError(f"Missing compiled catalog file: {out_path}")
            current = out_path.read_text(encoding="utf-8")
            if current != rendered:
                raise RuntimeError(f"Catalog drift detected in {out_path}. Run scripts/build_catalog.py.")
    else:
        for out_path in output_paths:
            out_path.parent.mkdir(parents=True, exist_ok=True)
            out_path.write_text(rendered, encoding="utf-8")

    return payload


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Compile and validate privacidad-mx catalog.")
    parser.add_argument(
        "--check",
        action="store_true",
        help="Verify compiled catalog.json files match Markdown sources without modifying them.",
    )
    args = parser.parse_args(argv)

    outputs = [
        ROOT / "catalog" / "catalog.json",
        ROOT / "web" / "data" / "catalog.json",
        ROOT / "skills" / "privacidad-mx" / "catalog.json",
    ]
    payload = compile_catalog(
        catalog_dir=ROOT / "catalog",
        output_paths=outputs,
        check_only=args.check,
    )
    mode = "Verified" if args.check else "Compiled"
    print(f"{mode} {payload['counts']['total']} entries: {payload['counts']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
