# Fortune Fable Group — quick concept

Dependency-free responsive website concept demonstrating the Website Craft
Plugin workflow.

Open `index.html` directly or serve the folder:

```bash
python3 -m http.server 8000
```

Project rationale, artifacts and verification evidence live under
`docs/website-factory/`.

The Commerce world links to the deployed Kota Jewels concept storefront at
`https://kota-jewels.vercel.app/websites/kota-jewels/v1/`.

## Editing pages

Every HTML page is written by `tools/build-pages.py`. Change the text there, then run
`uv run --with pillow python tools/build-pages.py`. `styles.css` and `script.js` are edited directly.

## Remaking the pictures

- `tools/grade-film.py`: colours the opening film (needs the black and white frames from commit `3414906`).
- `tools/grade-photos.py`: makes the one-gold-object photographs and the ending pictures.
- `brand/gold-source`: renders the gold mark. `gold.js` plays it and runs the light slider.
