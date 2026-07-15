from paletto.core import Color
from paletto.naming import nearest_name, slug


def test_nearest_exact():
    assert nearest_name(Color.from_hex("#0000ff")) == "blue"
    assert nearest_name(Color.from_hex("#ffffff")) == "white"


def test_nearest_close():
    # near dodgerblue
    assert nearest_name(Color.from_hex("#1f8ffe")) == "dodgerblue"


def test_slug_indexed():
    assert slug(Color.from_hex("#ff0000"), 0) == "red-1"
    assert slug(Color.from_hex("#ff0000"), 2) == "red-3"
