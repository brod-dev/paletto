"""paletto command-line interface."""
from __future__ import annotations
import argparse
import sys
from . import __version__
from .core import extract_palette, sort_palette
from .naming import slug
from .exporters import export, EXPORTERS
from .card import render_card

RESET = "\033[0m"


def _block(c) -> str:
    return f"\033[48;2;{c.r};{c.g};{c.b}m      {RESET}"


def _swatch_line(c, w, token) -> str:
    bar = _block(c)
    pct = f"{int(round(w * 100)):>3d}%"
    return f"  {bar}  {c.hex.upper()}  {pct}  \033[2m{token}{RESET}"


def preview(palette, name, stream=sys.stdout):
    stream.write(f"\n  \033[1m{name}\033[0m  \033[2m· {len(palette)} colors\033[0m\n\n")
    for i, (c, w) in enumerate(palette):
        stream.write(_swatch_line(c, w, slug(c, i)) + "\n")
    stream.write("\n")


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="paletto",
        description="Pull a polished color palette from any image.",
    )
    p.add_argument("image", nargs="?", help="path to a PNG/JPG image")
    p.add_argument("-n", "--count", type=int, default=6,
                   help="number of colors (default: 6)")
    p.add_argument("-f", "--format", choices=list(EXPORTERS),
                   help="print palette in this format instead of the preview")
    p.add_argument("--name", default="palette", help="palette / variable name")
    p.add_argument("--sort", choices=["weight", "luminance", "hue"],
                   default="weight", help="sort order (default: weight)")
    p.add_argument("--card", metavar="OUT.png",
                   help="also write a shareable swatch card PNG")
    p.add_argument("--seed", type=int, default=42,
                   help="clustering seed for reproducible palettes")
    p.add_argument("-o", "--output", metavar="FILE",
                   help="write exported palette to FILE instead of stdout")
    p.add_argument("-V", "--version", action="version",
                   version=f"paletto {__version__}")
    return p


def main(argv=None) -> int:
    args = build_parser().parse_args(argv)

    if not args.image:
        build_parser().print_help()
        print("\n  Tip: paletto photo.jpg -n 5 --card swatches.png\n")
        return 0
    if args.count < 1:
        print("error: --count must be at least 1", file=sys.stderr)
        return 2

    try:
        palette = extract_palette(args.image, count=args.count, seed=args.seed)
    except FileNotFoundError:
        print(f"error: no such image: {args.image}", file=sys.stderr)
        return 2
    except Exception as e:  # noqa: BLE001
        print(f"error: could not read image ({e})", file=sys.stderr)
        return 2

    palette = sort_palette(palette, args.sort)

    if args.card:
        render_card(palette, args.card, name=args.name)

    if args.format:
        text = export(palette, args.format, name=args.name)
        if args.output:
            with open(args.output, "w") as fh:
                fh.write(text)
            print(f"wrote {args.format} -> {args.output}", file=sys.stderr)
        else:
            sys.stdout.write(text)
    else:
        preview(palette, args.name)
        if args.card:
            print(f"  swatch card -> {args.card}\n")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
