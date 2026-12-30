from pathlib import Path
import sys
import zipfile
import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import package_skill  # noqa: E402


def test_validate_live_skill_directory():
    package_skill.validate_skill(ROOT / "skills" / "privacidad-mx")


def test_validate_skill_rejects_broken_reference(tmp_path):
    skill_dir = tmp_path / "broken-skill"
    skill_dir.mkdir()
    (skill_dir / "catalog.json").write_text("{}", encoding="utf-8")
    (skill_dir / "SKILL.md").write_text(
        "---\nname: broken-skill\ndescription: Test skill\n---\n\nRead `references/missing.md`.\n",
        encoding="utf-8",
    )
    with pytest.raises(ValueError, match="missing file"):
        package_skill.validate_skill(skill_dir)


def test_build_archive_contains_expected_files(tmp_path):
    out = tmp_path / "privacidad-mx.skill"
    package_skill.build_archive(ROOT / "skills" / "privacidad-mx", out)
    assert out.exists()
    with zipfile.ZipFile(out, "r") as zf:
        names = set(zf.namelist())
    assert "privacidad-mx/SKILL.md" in names
    assert "privacidad-mx/catalog.json" in names
    assert "privacidad-mx/scripts/plazos_arco.py" in names
    assert "privacidad-mx/references/escalamiento-sabg.md" in names
