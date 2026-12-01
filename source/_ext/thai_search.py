"""Search for Thai pages.

Sphinx has no Thai search language, and Thai is written without spaces between words, so the default splitter would
index whole phrases. This language indexes every Thai run as overlapping two-letter pieces (bigrams) and splits the
query the same way in the browser: a page matches when it holds every piece of the query, which is a close stand-in
for "the page contains this Thai word". Latin words (Blender's English UI) are indexed as in English.
"""

import re

from sphinx.search.en import SearchEnglish

THAI = "฀-๿"
_THAI_RUN = re.compile(f"[{THAI}]+")


def _pieces(token: str) -> list[str]:
    if not _THAI_RUN.search(token):
        return [token]
    out = []
    # A token can mix Thai and Latin letters; split it into runs first.
    for run in re.findall(f"[{THAI}]+|[^{THAI}]+", token):
        if _THAI_RUN.fullmatch(run):
            if len(run) < 2:
                out.append(run)
            else:
                out.extend(run[i:i + 2] for i in range(len(run) - 1))
        else:
            out.append(run)
    return out


class SearchThai(SearchEnglish):
    lang = "th"
    language_name = "Thai"

    js_splitter_code = r"""
function splitQuery(query) {
  const words = query.split(/[^\p{L}\p{M}\p{N}_]+/gu).filter((w) => w);
  const out = [];
  for (const w of words) {
    for (const run of w.match(/[฀-๿]+|[^฀-๿]+/g) || []) {
      if (/^[฀-๿]+$/.test(run) && run.length >= 2) {
        for (let i = 0; i < run.length - 1; i++) out.push(run.slice(i, i + 2));
      } else {
        out.push(run);
      }
    }
  }
  return out;
}
"""

    _word_re = re.compile(r"[\w฀-๿]+")

    def split(self, input: str) -> list[str]:
        words = []
        for token in self._word_re.findall(input):
            words.extend(_pieces(token))
        return words

    def stem(self, word: str) -> str:
        if _THAI_RUN.search(word):
            return word
        return super().stem(word)

    def word_filter(self, word: str) -> bool:
        if _THAI_RUN.search(word):
            return True
        return super().word_filter(word)


def setup(app):
    app.add_search_language(SearchThai)
    return {"parallel_read_safe": True, "parallel_write_safe": True}
