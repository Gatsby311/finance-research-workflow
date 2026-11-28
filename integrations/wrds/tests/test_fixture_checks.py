from pathlib import Path


ROOT = Path(__file__).parents[3]


def test_required_adapter_files_exist():
    required = [
        "README.md",
        "SOURCE.md",
        "skills/wrds-schema/SKILL.md",
        "skills/wrds-catalog/SKILL.md",
        "skills/wrds-compustat/SKILL.md",
        "skills/wrds-linking/SKILL.md",
        "protocols/wrds-pilot.md",
        "protocols/wrds-quality-check.md",
        "scripts/run_pilot.sh",
        "scripts/save_metadata.py",
    ]
    for relative in required:
        assert (ROOT / relative).is_file(), relative


def test_adapter_does_not_contain_credentials():
    text = (ROOT / "SOURCE.md").read_text(encoding="utf-8")
    assert "WRDS_PASSWORD=" not in text
    assert "YOUR_PASSWORD" not in text
