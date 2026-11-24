# Sphinx configuration for the Curvenet manual.
# Same stack as the Blender manual: Sphinx + the Furo theme, with Blender's blue as the brand colour.
# Pages are Markdown (MyST) instead of reStructuredText, so they are easy to edit.

project = "Curvenet"
author = "Curvenet"
copyright = "2026, Curvenet"
release = "1.0"

extensions = [
    "myst_parser",
    "sphinx_copybutton",
]

myst_enable_extensions = [
    "colon_fence",   # ::: blocks for notes, tips and figures
    "deflist",
    "attrs_inline",
]
myst_heading_anchors = 3

source_suffix = {".md": "markdown"}
exclude_patterns = ["_build"]

html_theme = "furo"
html_title = "Curvenet Manual"
html_static_path = ["_static"]
html_css_files = ["custom.css"]
html_show_sphinx = False
html_copy_source = False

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
