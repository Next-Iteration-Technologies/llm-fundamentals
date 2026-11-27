# -*- coding: utf-8 -*-
"""Build the SDLC Keynote Dark deck."""

import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from core import page
import slides_a
import slides_b

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "sdlc-keynote-dark-dcflow.html")


def main():
    slides = slides_a.build() + slides_b.build()
    html = page("SDLC: From Idea to Done \u00b7 DC Flow", "\n".join(slides))
    html = html.replace('<p class="sub step" style="font-size:', '<p class="sub step aft" style="font-size:')
    with open(os.path.abspath(OUT), "w", encoding="utf-8") as f:
        f.write(html)

    # ---- checks ----
    problems = []
    for pat, msg in [(r"https?://(?!www\.w3\.org/1999/xhtml)", "external URL"),
                     (r"\binnerHTML\b", "innerHTML"),
                     (r"src\s*=\s*[\"']https?:", "remote src"),
                     (r"@import", "@import"),
                     (r"url\(\s*https?:", "remote url()")]:
        for m in re.finditer(pat, html):
            problems.append("%s near: %s" % (msg, html[max(0, m.start() - 40):m.start() + 40].replace("\n", " ")))
    # unbalanced svg / section
    for tag in ("svg", "section", "div", "g", "text"):
        o = len(re.findall(r"<%s[ >]" % tag, html))
        c = len(re.findall(r"</%s>" % tag, html))
        sc = len(re.findall(r"<%s\b[^>]*/>" % tag, html))
        if o - sc != c:
            problems.append("tag imbalance <%s>: open=%d selfclose=%d close=%d" % (tag, o, sc, c))

    n = html.count('<section class="slide"')
    print("slides: %d" % n)
    print("size:   %.1f KB" % (len(html.encode("utf-8")) / 1024.0))
    titles = re.findall(r'data-title="([^"]*)"', html)
    missing = [t for t, nt in zip(titles, re.findall(r'data-notes="([^"]*)"', html)) if not nt.strip()]
    if missing:
        problems.append("slides without notes: %s" % missing)
    if problems:
        print("\nPROBLEMS:")
        for p in problems[:40]:
            print(" -", p)
    else:
        print("checks: OK")
    print("out:", os.path.abspath(OUT))


if __name__ == "__main__":
    main()
