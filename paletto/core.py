"""Core color model + palette extraction (deterministic k-means)."""
from __future__ import annotations
import random
from dataclasses import dataclass


def clamp(v: int) -> int:
    return 0 if v < 0 else 255 if v > 255 else int(round(v))


@dataclass(frozen=True)
class Color:
    r: int
    g: int
    b: int

    @classmethod
    def from_hex(cls, s: str) -> "Color":
        s = s.strip().lstrip("#")
        if len(s) == 3:
            s = "".join(c * 2 for c in s)
        if len(s) != 6:
            raise ValueError(f"invalid hex color: {s!r}")
        return cls(int(s[0:2], 16), int(s[2:4], 16), int(s[4:6], 16))

    @property
    def hex(self) -> str:
        return f"#{self.r:02x}{self.g:02x}{self.b:02x}"

    @property
    def rgb(self) -> tuple[int, int, int]:
        return (self.r, self.g, self.b)

    @property
    def luminance(self) -> float:
        # Rec. 709 relative luminance, 0..255
        return 0.2126 * self.r + 0.7152 * self.g + 0.0722 * self.b

    def readable_text(self) -> str:
        """Return '#000000' or '#ffffff' — whichever reads better on this color."""
        return "#000000" if self.luminance > 140 else "#ffffff"


def _dist2(a: tuple[int, int, int], b: tuple[int, int, int]) -> int:
    return (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2 + (a[2] - b[2]) ** 2


def kmeans(pixels, k: int, iterations: int = 20, seed: int = 42):
    """Deterministic k-means over RGB pixels. Returns list of (Color, weight)."""
    pixels = [tuple(p[:3]) for p in pixels]
    if not pixels:
        raise ValueError("no pixels to cluster")
    k = max(1, min(k, len(set(pixels))))
    rng = random.Random(seed)

    # k-means++ style seeding, but deterministic via the seeded rng
    centroids = [rng.choice(pixels)]
    while len(centroids) < k:
        d = [min(_dist2(p, c) for c in centroids) for p in pixels]
        total = sum(d) or 1
        target = rng.random() * total
        acc = 0
        chosen = pixels[-1]
        for p, dd in zip(pixels, d):
            acc += dd
            if acc >= target:
                chosen = p
                break
        centroids.append(chosen)

    counts = [0] * k
    for _ in range(iterations):
        sums = [[0, 0, 0] for _ in range(k)]
        counts = [0] * k
        for p in pixels:
            best, bi = None, 0
            for i, c in enumerate(centroids):
                dd = _dist2(p, c)
                if best is None or dd < best:
                    best, bi = dd, i
            sums[bi][0] += p[0]
            sums[bi][1] += p[1]
            sums[bi][2] += p[2]
            counts[bi] += 1
        moved = False
        for i in range(k):
            if counts[i]:
                nc = (
                    round(sums[i][0] / counts[i]),
                    round(sums[i][1] / counts[i]),
                    round(sums[i][2] / counts[i]),
                )
                if nc != centroids[i]:
                    moved = True
                centroids[i] = nc
        if not moved:
            break

    total = sum(counts) or 1
    result = [
        (Color(clamp(c[0]), clamp(c[1]), clamp(c[2])), counts[i] / total)
        for i, c in enumerate(centroids)
        if counts[i] > 0
    ]
    result.sort(key=lambda cw: cw[1], reverse=True)
    return result


def extract_palette(image_path: str, count: int = 6, sample: int = 200,
                    seed: int = 42):
    """Load an image, downsample, and return a palette as list of (Color, weight)."""
    from PIL import Image

    with Image.open(image_path) as im:
        im = im.convert("RGB")
        im.thumbnail((sample, sample))
        pixels = list(im.getdata())
    return kmeans(pixels, count, seed=seed)


def sort_palette(palette, by: str = "weight"):
    if by == "weight":
        return sorted(palette, key=lambda cw: cw[1], reverse=True)
    if by == "luminance":
        return sorted(palette, key=lambda cw: cw[0].luminance)
    if by == "hue":
        import colorsys

        def hue(cw):
            c = cw[0]
            return colorsys.rgb_to_hsv(c.r / 255, c.g / 255, c.b / 255)[0]

        return sorted(palette, key=hue)
    raise ValueError(f"unknown sort: {by}")
