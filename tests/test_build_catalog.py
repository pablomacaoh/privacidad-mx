import json
from pathlib import Path
import sys
import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import build_catalog  # noqa: E402


SAMPLE_MD = """# Test tier

| id | name | tier | sector | country_scope | privacy_notice_url | opt_out_method | opt_out_url | arco_email | requires_official_id | secondary_opt_out_notes | last_verified |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| bbva-mx | BBVA México | mx_controller | banking | MX | https://www.bbva.mx/aviso-privacidad.html | email_arco | https://www.bbva.mx/aviso-privacidad.html | derechosarco@bbva.com | true | Enviar oposición a finalidades secundarias | 2026-12-30 |
| apollo-io | Apollo.io | global_b2b | b2b_enrichment | GLOBAL_WITH_MX | https://www.apollo.io/privacy-policy | web_form | https://www.apollo.io/privacy-policy/remove | | false | Web form with email confirmation | 2026-12-30 |
"""


def test_parse_markdown_table_extracts_typed_entries():
    entries = build_catalog.parse_markdown_table(SAMPLE_MD, source_name="sample.md")
    assert len(entries) == 2
    assert entries[0]["id"] == "bbva-mx"
    assert entries[0]["requires_official_id"] is True
    assert entries[1]["id"] == "apollo-io"
    assert entries[1]["requires_official_id"] is False
    assert entries[1]["arco_email"] == ""


def test_validate_entries_rejects_duplicate_ids():
    entries = build_catalog.parse_markdown_table(SAMPLE_MD, source_name="sample.md")
    dup = dict(entries[0])
    entries.append(dup)
    schema = json.loads((ROOT / "catalog" / "schema.json").read_text(encoding="utf-8"))
    with pytest.raises(ValueError, match="Duplicate"):
        build_catalog.validate_catalog_payload(
            build_catalog.build_payload(entries),
            schema=schema,
        )


def test_validate_entries_rejects_invalid_enum():
    entries = build_catalog.parse_markdown_table(SAMPLE_MD, source_name="sample.md")
    entries[0]["tier"] = "unknown_tier"
    schema = json.loads((ROOT / "catalog" / "schema.json").read_text(encoding="utf-8"))
    with pytest.raises(ValueError):
        build_catalog.validate_catalog_payload(
            build_catalog.build_payload(entries),
            schema=schema,
        )


def test_compile_directory_writes_json_outputs(tmp_path):
    cat_dir = tmp_path / "catalog"
    web_data_dir = tmp_path / "web" / "data"
    cat_dir.mkdir(parents=True)
    web_data_dir.mkdir(parents=True)
    (cat_dir / "controladores-mx.md").write_text(SAMPLE_MD, encoding="utf-8")
    (cat_dir / "schema.json").write_text(
        (ROOT / "catalog" / "schema.json").read_text(encoding="utf-8"),
        encoding="utf-8",
    )

    payload = build_catalog.compile_catalog(
        catalog_dir=cat_dir,
        output_paths=[cat_dir / "catalog.json", web_data_dir / "catalog.json"],
    )
    assert payload["counts"]["total"] == 2
    assert payload["counts"]["mx_controller"] == 1
    assert payload["counts"]["global_b2b"] == 1
    assert (cat_dir / "catalog.json").exists()
    assert (web_data_dir / "catalog.json").exists()
