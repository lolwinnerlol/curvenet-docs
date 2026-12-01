"""Build the manual in every language, warnings as errors.

    python tools/build_site.py            -> build/site/ (English at the root, Thai in build/site/th/)
    python tools/build_site.py --update   -> first refresh the .pot templates and the Thai .po files from the English

English is the source. Each other language is built from locale/<lang>/LC_MESSAGES/*.po into a folder of its own.
Every build is from scratch (-E), so a changed .po file always reaches the page and the search index.
"""

import argparse
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "source"
BUILD = ROOT / "build"
SITE = BUILD / "site"
LANGUAGES = ["en", "th"]  # keep in step with LANGUAGES in source/conf.py


def run(*args: str) -> None:
    print("+", " ".join(args), flush=True)
    subprocess.run(args, check=True)


def update_translations() -> None:
    run(sys.executable, "-m", "sphinx", "-b", "gettext", "-E", "-q", str(SOURCE), str(BUILD / "gettext"))
    for lang in LANGUAGES[1:]:
        run(sys.executable, "-m", "sphinx_intl", "update", "-p", str(BUILD / "gettext"), "-l", lang,
            "-d", str(ROOT / "locale"))


def build() -> None:
    if SITE.exists():
        shutil.rmtree(SITE)
    for lang in LANGUAGES:
        out = SITE if lang == "en" else SITE / lang
        run(sys.executable, "-m", "sphinx", "-b", "html", "-E", "-W", "--keep-going", "-q",
            "-D", f"language={lang}", "-d", str(BUILD / "doctrees" / lang), str(SOURCE), str(out))
    print(f"Built {', '.join(LANGUAGES)} into {SITE}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--update", action="store_true", help="refresh the .pot and .po files first")
    args = parser.parse_args()
    if args.update:
        update_translations()
    build()


if __name__ == "__main__":
    main()
