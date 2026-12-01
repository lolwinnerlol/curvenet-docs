# คู่มือ Curvenet (Curvenet docs, Thai)

The Thai user documentation for Curvenet, a Blender add-on for face rigging with a net of curves.
Built with [MkDocs Material](https://squidfunk.github.io/mkdocs-material/), published to GitHub Pages.

คู่มือภาษาไทยของ Curvenet อ่านได้ที่ <https://lolwinnerlol.github.io/curvenet-docs/>

## Preview while you edit

```powershell
py -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt
.\.venv\Scripts\mkdocs serve
```

Open http://127.0.0.1:8000. The page reloads on every save.

## Build once

```powershell
.\.venv\Scripts\mkdocs build --strict
```

The site is in `site\`. `--strict` fails on a broken link, a missing anchor or a page left out of `nav`.

## Writing

- Pages are Markdown in `docs/`. The order of the sidebar is `nav` in `mkdocs.yml`.
- The add-on's UI is English. Write Blender's menu paths and labels exactly as Blender shows them, in bold:
  **Armature > Curvenet > Bind**. Keys: `++ctrl+p++`, `++tab++`, `++num-separator++` (pymdownx.keys).
- Notes: `!!! note "..."`, `!!! tip`, `!!! warning`.
- A screenshot not taken yet: a `!!! screenshot "..."` box with a one-line description, plus an HTML comment
  `<!-- SCREENSHOT: images/<name>.png ... -->`. Find them all with `grep -rn "SCREENSHOT:" docs`.
- Put screenshots in `docs/images/` and place them with `![what it shows](../images/name.png)`.
  Use the stand-in test head or a character cleared for publishing. Never a production character.
- Text waiting for the owner's decision is marked `<!-- OWNER: ... -->`.
- Give a heading an explicit id (`## Title {#id}`) when another page links to it.

## Publish

`.github/workflows/docs.yml` builds with `--strict` on every push and pull request, and publishes `main` to GitHub
Pages. In the repository's **Settings > Pages**, set **Source** to **GitHub Actions** once.
