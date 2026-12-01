# Sphinx configuration for the Curvenet manual.
# Same stack as the Blender manual: Sphinx + the Furo theme, with Blender's blue as the brand colour.
# Pages are Markdown (MyST) instead of reStructuredText, so they are easy to edit.
# English is the source; the Thai translation lives in ../locale/th/LC_MESSAGES (gettext, as the Blender manual does).

import os
import sys

sys.path.insert(0, os.path.abspath("_ext"))

project = "Curvenet"
author = "Curvenet"
copyright = "2026, Curvenet. Snow character: Blender Studio, CC BY 4.0"
release = "0.9.0 beta"
version = "0.9"

extensions = [
    "myst_parser",
    "sphinx_copybutton",
    "thai_search",
]

myst_enable_extensions = [
    "colon_fence",   # ::: blocks for notes, tips and figures
    "deflist",
    "attrs_inline",
]
myst_heading_anchors = 3

source_suffix = {".md": "markdown"}
exclude_patterns = ["_build", "_ext"]

# Translation (sphinx-intl). One .po file per page.
language = "en"
locale_dirs = ["../locale/"]
gettext_compact = False
gettext_uuid = False
gettext_location = False

# The languages the site is built in, for the language switch. The English site is the root; each other language is a
# folder below it ("th/").
LANGUAGES = [("en", "English"), ("th", "ไทย")]

html_theme = "furo"
html_title = "Curvenet Manual"
html_static_path = ["_static"]
html_css_files = ["custom.css"]
html_templates_path = ["_templates"]
templates_path = ["_templates"]
html_show_sphinx = False
html_copy_source = False
html_last_updated_fmt = None

html_sidebars = {
    "**": [
        "sidebar/scroll-start.html",
        "sidebar/brand.html",
        "sidebar/language.html",
        "sidebar/search.html",
        "sidebar/navigation.html",
        "sidebar/scroll-end.html",
    ]
}

html_context = {"curvenet_languages": LANGUAGES}

html_theme_options = {
    "light_css_variables": {
        "color-brand-primary": "#265787",
        "color-brand-content": "#265787",
    },
    "dark_css_variables": {
        "color-brand-primary": "#6ea6dd",
        "color-brand-content": "#6ea6dd",
    },
    "navigation_with_keys": True,
}

# The site title is not a translatable string in Sphinx: set it per language.
HTML_TITLES = {"en": "Curvenet Manual", "th": "คู่มือ Curvenet"}


def _title_for_language(app, config):
    config.html_title = HTML_TITLES.get(config.language, HTML_TITLES["en"])


def setup(app):
    app.connect("config-inited", _title_for_language)
