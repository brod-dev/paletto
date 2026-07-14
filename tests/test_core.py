from paletto.core import Color, kmeans, sort_palette, clamp


def test_hex_roundtrip():
    assert Color.from_hex("#1e90ff").hex == "#1e90ff"
    assert Color.from_hex("fff").hex == "#ffffff"
    assert Color.from_hex("#000").rgb == (0, 0, 0)


def test_hex_invalid():
    import pytest
    with pytest.raises(ValueError):
        Color.from_hex("xyz12")


def test_clamp():
    assert clamp(-5) == 0
    assert clamp(300) == 255
    assert clamp(128) == 128


def test_luminance_and_readable_text():
    assert Color.from_hex("#ffffff").readable_text() == "#000000"
    assert Color.from_hex("#000000").readable_text() == "#ffffff"


def test_kmeans_deterministic():
    pixels = [(255, 0, 0)] * 30 + [(0, 0, 255)] * 10
    a = kmeans(pixels, 2, seed=7)
    b = kmeans(pixels, 2, seed=7)
    assert [(c.hex, round(w, 3)) for c, w in a] == \
           [(c.hex, round(w, 3)) for c, w in b]


def test_kmeans_finds_two_clusters():
    pixels = [(250, 5, 5)] * 20 + [(5, 5, 250)] * 20
    pal = kmeans(pixels, 2, seed=1)
    assert len(pal) == 2
    hexes = {c.hex for c, _ in pal}
    # red-ish and blue-ish present
    assert any(c.r > 200 for c, _ in pal)
    assert any(c.b > 200 for c, _ in pal)


def test_kmeans_weights_sum_to_one():
    pixels = [(10, 10, 10)] * 5 + [(200, 200, 200)] * 15
    pal = kmeans(pixels, 2, seed=3)
    assert abs(sum(w for _, w in pal) - 1.0) < 1e-6


def test_sort_luminance():
    pal = [(Color.from_hex("#ffffff"), 0.5), (Color.from_hex("#000000"), 0.5)]
    s = sort_palette(pal, "luminance")
    assert s[0][0].hex == "#000000"
