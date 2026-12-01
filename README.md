# Curvenet Manual

The user manual for the Curvenet Blender add-on, in English and Thai. Built the way the Blender manual is: Sphinx with
the Furo theme, and gettext for the translation. Pages are Markdown (MyST) in `source/`; English is the source, and the
Thai lives in `locale/th/LC_MESSAGES/` as one `.po` file per page.

Published at <https://lolwinnerlol.github.io/curvenet-docs/> (English) and
<https://lolwinnerlol.github.io/curvenet-docs/th/> (ไทย). Each page has a language switch at the top of the sidebar.

## First-time setup

```powershell
py -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt
```

## Build both languages

```powershell
.\.venv\Scripts\python tools\build_site.py
```

The site is in `build\site` (English at the root, Thai in `build\site\th`). Warnings are errors: a broken link, a
missing anchor or broken markup in a translation fails the build.

## Preview the English while you edit

```powershell
.\.venv\Scripts\sphinx-autobuild source build\html
```

Then open http://127.0.0.1:8000. The page reloads on every save.

## Translate

1. Edit the English in `source/`.
2. Refresh the Thai files: `.\.venv\Scripts\python tools\build_site.py --update`. New or changed paragraphs appear in
   the `.po` files with an empty or `fuzzy` `msgstr`.
3. Fill in each `msgstr` in `locale/th/LC_MESSAGES/<page>.po` (Poedit or any text editor). Keep every `{kbd}`,
   `{menuselection}`, `**bold**` and link target exactly as in the `msgid`, with a space on each side in Thai text.
   Leave a `msgstr` empty when there is nothing to translate (a key, an English UI name): the English shows through.
4. Remove the `#, fuzzy` line once a changed entry is checked; fuzzy entries are not used.
5. Build both languages.

Blender's interface and the add-on's are English, so the Thai pages keep every menu, button and mode name exactly as
Blender shows it.

## Writing

- Keys: ``{kbd}`Ctrl-P` ``. Menus: ``{menuselection}`Pose --> Curvenet --> Test Poses` ``.
- Notes: a `:::{note}` ... `:::` block (also `tip`, `warning`).
- Images go in `source/images/` and are placed with `![What it shows](../images/name.png)`. The character in the
  pictures is Snow by Blender Studio (CC BY 4.0); the credit is on the home page and in the footer.
- A YouTube video: `<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/VIDEO_ID" allowfullscreen></iframe></div>`.
- Each page marks the screenshots it still needs with an HTML comment starting `SCREENSHOT:`, and text waiting for the
  owner's decision with `OWNER:`.
- Search: Sphinx has no Thai search, so `source/_ext/thai_search.py` indexes Thai text as two-letter pieces and splits
  the query the same way in the browser.

## Publish

`.github/workflows/docs.yml` builds both languages on every push and pull request, and publishes `main` to GitHub
Pages (**Settings > Pages > Source: GitHub Actions**).
