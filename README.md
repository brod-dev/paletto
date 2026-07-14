<p align="center">
  <img src="logo.svg" width="96" height="96" alt="paletto logo">
</p>

<h1 align="center">paletto</h1>

<p align="center">Pull a polished color palette from any image — right in your terminal.</p>

<p align="center">
  <img src="screenshot.png" width="720" alt="paletto extracting a palette in the terminal">
</p>

## What it is

paletto reads any PNG or JPG and pulls out the colors that actually matter, then hands them back in the format you'll use next: CSS custom properties, SCSS variables, JSON tokens, or a shareable swatch card. Every color comes with a friendly name and how much of the image it covers, so you can tell a hero color from an accent at a glance.

It runs entirely on your machine — no uploads, no accounts, no per-image credits.

## Who it's for

Front-end developers, brand and UI designers, and indie makers who need a clean, dependable palette from a photo, screenshot, or mood board without opening a heavyweight design app.

## Install

```bash
pip install -r requirements.txt
```

## Use

```bash
# Preview a palette in the terminal
python -m paletto photo.jpg -n 5

# Export ready-to-paste CSS variables
python -m paletto photo.jpg -n 6 -f css --name brand

# Write SCSS to a file and drop a swatch card next to it
python -m paletto photo.jpg -f scss -o _brand.scss --card brand.png
```

Or install it as a command and just call `paletto`:

```bash
pip install .
paletto photo.jpg -n 5 --card swatches.png
```

## Features

- **Real extraction, not guesswork** — a seeded k-means pass finds the dominant colors and reports each one's share of the image.
- **Formats you'll actually paste** — CSS variables, SCSS variables + map, JSON tokens, or plain text.
- **Named colors** — every swatch gets a stable, human-friendly token (`steelblue-2`) based on the nearest CSS color.
- **Shareable swatch cards** — export a clean PNG palette card for handoff or a README.
- **Reproducible** — same image and `--seed` always give the same palette.
- **True-color terminal preview** — see the colors, not just the hex codes.
- **Sort your way** — by weight, luminance, or hue.

## Options

| Flag | Description |
| --- | --- |
| `-n, --count` | Number of colors to extract (default: 6) |
| `-f, --format` | `css`, `scss`, `json`, or `txt` |
| `--name` | Palette / variable name |
| `--sort` | `weight`, `luminance`, or `hue` |
| `--card OUT.png` | Also write a swatch card image |
| `--seed` | Clustering seed for reproducible palettes |
| `-o, --output` | Write export to a file |

## Development

```bash
pip install -r requirements.txt pytest
python -m pytest
```

## License

MIT — see [LICENSE](LICENSE).
