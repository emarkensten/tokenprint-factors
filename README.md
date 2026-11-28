# Tokenprint factors

Public emission factors for [Tokenprint](https://github.com/emarkensten/tokenprint), the macOS menu bar app that estimates the energy and climate footprint of Claude use.

The app ships with a built-in copy and checks `https://emarkensten.github.io/tokenprint-factors/v1/factors.json` once a day. It only adopts a file that passes its checks and has a higher `version` than the one it already has.

- `factors/v1/factors.json`: the factors (schema 1)
- `factors/index.html`: a page that shows them
- `scripts/check-factors.py`: the same checks as the app; the publish workflow runs them before every deploy, and changed numbers must come with a higher version.

Edit `factors/v1/factors.json` on `main`, raise `version`, and the workflow publishes it to GitHub Pages.
