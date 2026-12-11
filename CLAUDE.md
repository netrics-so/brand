# Working on netrics-so/brand

This repository is the single source of truth for the netrics brand. The
rules are in `BRAND.md`; read it before changing anything here or anything
brand-related in another netrics repository.

- Public repository. Nothing private goes in: no production details, IDs,
  tokens, account names or internal plans.
- Never edit generated files by hand (`assets/svg/*`, `tokens/*`): change
  `tools/gen_kit.py` and run it. Hand-made files: `BRAND.md`, `README.md`,
  `guide.html`, `assets/web/site.webmanifest`, `assets/web/head-snippet.html`.
- After a change, render the PNGs again, open `guide.html` in a browser and
  look at it, then update the copies in the repositories listed in
  `BRAND.md` → "Where the brand is used".
- The name is always lowercase: netrics.
- Branch from `main`, squash-merge via pull request.
