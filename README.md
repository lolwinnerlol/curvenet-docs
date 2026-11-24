# Curvenet Manual

The user manual for the Curvenet Blender add-on. Built the way the Blender manual is: Sphinx with the Furo theme.
Pages are Markdown (MyST) in `source/`.

## Preview while you edit

```powershell
.\.venv\Scripts\sphinx-autobuild source build\html
```

Then open http://127.0.0.1:8000. The page reloads on every save.

## Build once

```powershell
.\.venv\Scripts\sphinx-build -M html source build
```

The site is in `build\html`.

## First-time setup

```powershell
py -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt
```

## Writing

- Keys: ``{kbd}`Ctrl-P` ``. Menus: ``{menuselection}`Pose --> Curvenet --> Test Poses` ``.
- Notes: a `:::{note}` ... `:::` block (also `tip`, `warning`).
- Images go in `source/images/` and are placed with `![What it shows](../images/name.png)`.
- A YouTube video: `<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/VIDEO_ID" allowfullscreen></iframe></div>`.
- Each page marks the screenshots it still needs with an HTML comment starting `SCREENSHOT:`.

## Publish

`.github/workflows/docs.yml` builds the site and publishes it to GitHub Pages on every push to `main`. In the repository's
**Settings > Pages**, set **Source** to **GitHub Actions** once.
