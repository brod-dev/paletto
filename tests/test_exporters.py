import json
from paletto.core import Color
from paletto.exporters import export, to_css, to_scss, to_json, to_txt

PAL = [(Color.from_hex("#1e90ff"), 0.6), (Color.from_hex("#ffd700"), 0.4)]


def test_css():
    out = to_css(PAL, "brand")
    assert ":root {" in out and "--" in out and "#1e90ff" in out


def test_scss():
    out = to_scss(PAL, "brand")
    assert "$brand: (" in out and "#ffd700" in out


def test_json_valid():
    data = json.loads(to_json(PAL, "brand"))
    assert data["name"] == "brand"
    assert len(data["colors"]) == 2
    assert data["colors"][0]["hex"] == "#1e90ff"
    assert data["colors"][0]["rgb"] == [30, 144, 255]


def test_txt():
    out = to_txt(PAL)
    assert "#1E90FF" in out.upper()
    assert "60%" in out


def test_export_dispatch():
    assert export(PAL, "css").startswith("/*")


def test_export_unknown():
    import pytest
    with pytest.raises(ValueError):
        export(PAL, "yaml")
