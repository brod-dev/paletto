"""Map a color to the nearest CSS named color, plus a friendly slug."""
from __future__ import annotations
from .core import Color

# A curated subset of CSS named colors (name -> hex).
CSS_COLORS = {
    "black": "#000000", "white": "#ffffff", "gray": "#808080",
    "silver": "#c0c0c0", "dimgray": "#696969", "gainsboro": "#dcdcdc",
    "red": "#ff0000", "firebrick": "#b22222", "crimson": "#dc143c",
    "tomato": "#ff6347", "coral": "#ff7f50", "salmon": "#fa8072",
    "orange": "#ffa500", "darkorange": "#ff8c00", "gold": "#ffd700",
    "yellow": "#ffff00", "khaki": "#f0e68c", "olive": "#808000",
    "greenyellow": "#adff2f", "lime": "#00ff00", "forestgreen": "#228b22",
    "green": "#008000", "seagreen": "#2e8b57", "teal": "#008080",
    "turquoise": "#40e0d0", "cyan": "#00ffff", "skyblue": "#87ceeb",
    "steelblue": "#4682b4", "dodgerblue": "#1e90ff", "blue": "#0000ff",
    "navy": "#000080", "royalblue": "#4169e1", "slateblue": "#6a5acd",
    "indigo": "#4b0082", "purple": "#800080", "violet": "#ee82ee",
    "magenta": "#ff00ff", "orchid": "#da70d6", "plum": "#dda0dd",
    "pink": "#ffc0cb", "hotpink": "#ff69b4", "brown": "#a52a2a",
    "sienna": "#a0522d", "chocolate": "#d2691e", "peru": "#cd853f",
    "tan": "#d2b48c", "wheat": "#f5deb3", "beige": "#f5f5dc",
    "ivory": "#fffff0", "mintcream": "#f5fffa", "lavender": "#e6e6fa",
    "slategray": "#708090", "darkslategray": "#2f4f4f", "midnightblue": "#191970",
}

_LOOKUP = {name: Color.from_hex(hx).rgb for name, hx in CSS_COLORS.items()}


def nearest_name(color: Color) -> str:
    """Return the closest CSS color name for a given Color."""
    target = color.rgb

    def d2(rgb):
        return sum((a - b) ** 2 for a, b in zip(rgb, target))

    return min(_LOOKUP, key=lambda n: d2(_LOOKUP[n]))


def slug(color: Color, index: int) -> str:
    """A stable, human-friendly token name, e.g. 'steelblue-2'."""
    return f"{nearest_name(color)}-{index + 1}"
