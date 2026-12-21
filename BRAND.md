# netrics brand rules

This file is the single source of truth for the netrics brand: logo, colours,
type and how to use them. Every netrics repository follows it. The visual
version, with every logo variant shown live, is [`guide.html`](guide.html).

## The idea

The symbol is a **split-flap tile**, the wall display in train stations and
airports that updates itself. The n is the character that has just flipped.
That is netrics: your numbers on the wall, up to date, and nobody has to touch
the screen.

## Logo

| Use | File |
|---|---|
| Default (light backgrounds) | `assets/svg/netrics-horizontal.svg` |
| Dark backgrounds | `assets/svg/netrics-horizontal-on-dark.svg` |
| Narrow spaces, centred layouts | `assets/svg/netrics-stacked.svg`, `-on-dark.svg` |
| Symbol alone (avatars, app chrome, corner of a TV screen) | `assets/svg/netrics-symbol.svg` (`-tight.svg` without padding) |
| One colour (print, stamps, engraving, single-colour UI) | `-ink.svg` (graphite), `-paper.svg` (reversed), `-black.svg`, `-white.svg` |
| Below 28 px (favicons, tab icons) | `assets/svg/netrics-symbol-small.svg`, `assets/web/favicon.svg` |
| On an orange surface | `assets/svg/netrics-n-paper.svg` (the n alone) |
| Wordmark only | `assets/svg/netrics-wordmark.svg` (`-paper`, `-orange`) |
| The name in tiles (headers, TV splash, top shelf, merch) | `assets/svg/netrics-board.svg` (`-ink`, `-paper`) |
| App icon | `assets/app/app-icon-1024.svg`; tvOS layers `assets/app/tvos-icon-*-{back,front}.svg` |
| Motion | `assets/motion/netrics-flip.svg` |

Rules:

- Use the files. Never redraw the symbol or retype the wordmark.
- Clear space: ¼ of the tile's height on every side.
- Minimum size: symbol 28 px (smaller: use the small cut), horizontal lockup
  110 px wide on screens, 30 mm in print.
- Don't recolour, rotate, stretch, outline, shadow, glow or add gradients.
- Don't put the orange tile on orange; use the n alone or the reversed version.
- The name is always lowercase: **netrics**, also in running text and at the
  start of a sentence.

## Colour

Tokens: `tokens/tokens.css`, `tokens/tokens.json`, `tokens/NetricsBrand.swift`.

| Token | Hex | Use |
|---|---|---|
| `signal-orange` | `#FF5A1F` | Logo; accent, links and highlights on dark surfaces (5.6:1 on graphite) |
| `signal-deep` | `#C93D0A` | Orange text and links on light surfaces (5.1:1 on white, 4.5:1 on paper) |
| `graphite` | `#161A21` | Text, one-colour logo, dark surfaces |
| `paper` | `#F4F2EE` | Light surfaces, reversed logo |

- Signal orange is the only accent. Don't introduce a second brand colour;
  status colours (ok, warning, error) are UI colours, not brand colours.
- Signal orange on white is 3.1:1: logo and large shapes only, never text.
- White on signal orange (3.1:1) is fine for icons and bold labels ≥ 18 px.

## Type

- Typeface: **Manrope** (SIL Open Font License, `fonts/manrope/`), the same
  family the web app uses.
- The wordmark is Manrope ExtraBold, tracking −20, turned into outlines.

## Motion

One movement: the flip. The top half falls, the bottom half lands, about
0.8 s in total, accelerating as it falls and easing as it lands. Use it for
refreshes, loading and the TV splash screen. With reduced motion turned on,
show the still symbol.

## Where the brand is used

Repositories keep copies of the files they need (builds cannot read this
repository). When this repository changes, update the copies listed here in
the same week, and keep this table current when a copy is added or moved.

| Repository | What | Where | Status |
|---|---|---|---|
| netrics-so/netrics | Logo component: `assets/svg/netrics-horizontal.svg`, `netrics-horizontal-on-dark.svg`, `netrics-symbol.svg`, `netrics-symbol-paper.svg`, `netrics-symbol-small.svg`, `netrics-board.svg`, `netrics-board-paper.svg`; `assets/motion/netrics-flip.svg` (the board's flip follows it); checksums in a manifest; the four colours as `--brand-*` tokens | packages/ui/src/brand (motion file in `motion/`), packages/ui/src/styles/tokens.css | pending in netrics-so/netrics#1347 (web redesign branch, milestone 18); on main when the redesign merges |
| netrics-so/netrics | Web app icons: `assets/web/favicon.svg`, `assets/web/favicon.ico`, `assets/web/apple-touch-icon.png` | apps/web/src/app (as `icon.svg`, `favicon.ico`, `apple-icon.png`) | pending in netrics-so/netrics#1347 (web redesign branch, milestone 18); on main when the redesign merges |
| netrics-so/netrics | tvOS app icon (layered), top shelf, colours | apps/tvos | planned |
| netrics-so/website | Favicon, apple-touch icon, OG image, header logo, accent colour | public/, src/app | planned |
| netrics-so/tv | Favicon, logo on the pairing page | | planned |

## Changing the brand

1. Change `tools/gen_kit.py` (geometry, colours) and run it (see README).
2. Render the PNGs again and check `guide.html` in a browser.
3. Update this file and `guide.html` if a rule changed.
4. Update the copies listed under "Where the brand is used".
