from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_attribution_report_is_explicitly_fictional():
    doc = (ROOT / "03-implementation/technical-attribution-report_en.md").read_text(encoding="utf-8")
    assert "fictional exercise" in doc.lower()
    assert "not an intelligence product" in doc
    assert "does not, by itself, establish" in doc
