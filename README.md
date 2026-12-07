# B&B brand assets

The official **B|B mark** of B&B Enterprise Solutions, ready to use: vector (SVG), PNG, favicon and app icons, and the images of the GitHub organization.

**Gallery and links:** https://b-b-enterprise-solutions.github.io/brand/

## Files

| File | Use |
|---|---|
| `logo/bnb-mark-black.svg` · `.png` | Mark on light backgrounds |
| `logo/bnb-mark-white.svg` · `.png` | Mark on dark backgrounds |
| `logo/bnb-mark.svg` | Follows the viewer's system theme (black on light, white on dark) |
| `logo/bnb-mark-header-black.svg` · `.png` | **Headers and shell bars** (SAP Build Work Zone, Fiori launchpad) on light themes: 37 × 32 px, tight box, size declared in the file (PNG at 2×: 74 × 64) |
| `logo/bnb-mark-header-white.svg` · `.png` | Same, for dark themes and dark header bars |
| `logo/bnb-mark-header-bold-black.svg` · `.png` / `-bold-white` | **Bold header variants (recommended in headers):** same drawing with the strokes optically thickened, so the mark keeps the weight of a bold title at 32 px |
| `logo/bnb-mark-header-badge.svg` | **Header badge for any theme:** the white mark (slightly thickened stroke) on a black rounded square, 32 × 32 px declared. One file for light and dark themes (for example a Work Zone site whose users switch themes). SVG only for now |
| `favicon/favicon.svg` · `favicon-32.png` | Browser favicon (white mark on a black rounded square) |
| `favicon/app-icon.svg` · `apple-touch-icon.png` (180) · `icon-512.png` | App and home-screen icons (square; the platform rounds the corners) |
| `social/github-avatar.png` | Avatar of the GitHub organization (1000 × 1000) |
| `social/github-banner.png` | Banner of the organization's profile README (2560 × 720) |

Public URL of any file: `https://b-b-enterprise-solutions.github.io/brand/<path>`, for example `https://b-b-enterprise-solutions.github.io/brand/logo/bnb-mark-black.svg`.

## How to use it

- **Link or copy these files; never redraw the mark.** Older hand-drawn versions (equal bowls in both B's, for example the former `MurilloNadalBnB/SVG-Logo` and the GENB mock's `webapp/img/logo*.svg`) are not faithful to the brand.
- **SAP Build Work Zone** (site logo, favicon): use the **bold header** variants (`logo/bnb-mark-header-bold-black.svg`, or `-bold-white` on a dark header); the regular header variants are the lighter alternative. If users can switch between light and dark themes, use **`logo/bnb-mark-header-badge.svg`**: the site takes one logo for every theme, and a transparent black or white mark disappears on one of them. The general `bnb-mark-*.svg` files have no declared size and can collapse to zero width in a header bar. If the site does not accept SVG, use the header PNG.
- **Inside applications** (UI5, Fiori, CAP): copy the SVG into the app instead of loading it from this site at runtime. Customer networks and content security policies may block `github.io`.
- Keep clear space around the mark of at least the width of the divider gap; do not stretch, recolor (other than black or white), add effects or rotate it.
- Text next to the mark: **Montserrat**.

## The mark

- The "B" is the real outline of the brand font, **Code Light**, extracted with fontTools into [`source/B.path`](source/B.path) and [`source/B.bounds`](source/B.bounds). The font file is not part of this repository.
- Proportions measured on the official logo (bnb-eu.com): the second B is the first turned 180° and sits 19% of the letter height lower; the thin divider is 1.71× the letter height, centered between them.
- The stroke is the brand's own (thin). At small sizes it falls under one pixel, so the bold header variants thicken it optically (60 logo units, same geometry); for icons, prefer the favicon files.

## Rebuild

```bash
python3 source/build.py            # SVGs in logo/ and favicon/, from B.path
npm i playwright && node source/render.mjs   # PNGs (needs Google Chrome)
```

## Rights

© 2026 B&B Enterprise Solutions. All rights reserved. The B|B mark and "B&B Enterprise Solutions" are trademarks of B&B Enterprise Solutions. These files are public so they can be linked from B&B's own sites and products; they are **not** licensed for use by third parties. See [LICENSE](LICENSE).
