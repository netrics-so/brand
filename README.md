# netrics brand

Logo, colours, type and usage rules for [netrics](https://github.com/netrics-so/netrics).

- **Rules:** [BRAND.md](BRAND.md)
- **Visual guide:** [guide.html](guide.html) (open it in a browser)
- **Files:** `assets/` (SVG masters, PNGs, web icons, app and tvOS icons,
  social images, motion), `tokens/` (CSS, JSON, Swift), `fonts/` (Manrope, OFL)

## Layout

| Folder | What |
|---|---|
| `assets/svg/` | Masters: symbol, small cut, the n alone, wordmark, lockups, board, one-colour versions |
| `assets/png/` | PNG renders: symbol 1024, lockups and board 2000 wide, app icons, tvOS layers and top shelf, OG image, avatar |
| `assets/web/` | `favicon.ico`, `favicon.svg`, favicon PNGs, apple-touch icon, icon-192/512, maskable-512, `site.webmanifest`, `head-snippet.html` |
| `assets/app/` | App icon 1024, tvOS layered icon (back + front) at 400×240, 800×480, 1280×768, top shelf 1920×720 |
| `assets/social/` | OG image 1200×630, avatar 512 |
| `assets/motion/` | The flip (animated SVG, CSS only) |
| `tokens/` | Colour and type tokens, generated |
| `tools/` | `gen_kit.py` builds every SVG and the tokens |
| `explorations/` | The concepts that led to the logo (December 2026), kept for reference |

## Rebuilding

```sh
python3 -m venv .venv && .venv/bin/pip install -r tools/requirements.txt
.venv/bin/python tools/gen_kit.py
```

This writes the SVGs under `assets/` (except `assets/web/` and the `-black` /
`-white` variants) and everything in `tokens/`. PNGs and the web icon set are
rendered from the SVGs at the sizes listed above. Any SVG renderer works; the
current files were rendered with headless Chrome. `favicon.ico` holds 16, 32
and 48 px from `netrics-symbol-small.svg`.

## Licence

The netrics name and logo are trademarks of the netrics project. The files
here may be used to refer to netrics (articles, integrations, links, talks),
not as the logo of another product or in a way that suggests endorsement.
Manrope is licensed under the SIL Open Font License 1.1 (`fonts/manrope/OFL.txt`).
The code in `tools/` is MIT-licensed.
