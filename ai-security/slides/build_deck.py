#!/usr/bin/env python3
"""Build the AI security deck from the individual slides in this folder.

    python slides/build_deck.py            # from ai-security/, or from anywhere
    python slides/build_deck.py --no-pdf   # HTML only, skip the browser steps
    python slides/build_deck.py 05-llm01   # also re-render only these slides' PNGs

Outputs:
    ../owasp-llm-top10-deck.html   one self-contained page (deck.css inlined); arrows / space / PageUp-Down / Home / End
                                   to move, F for fullscreen, #5 in the URL opens slide 5. Prints one slide per page.
    ../owasp-llm-top10-deck.pdf    printed from it by headless Edge or Chrome, one 1920x1080 page per slide
    png/<slide>.png                each slide rendered at 1920x1080, to check the layout

Same approach as benz-loda/media/slides/build-deck.sh (the caveats deck), in Python so it runs on Windows too.
Speaker notes are not in the deck: they are in ../trainer-notes.md, one section per slide in this order.
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT_HTML = HERE.parent / "owasp-llm-top10-deck.html"
OUT_PDF = HERE.parent / "owasp-llm-top10-deck.pdf"
PNG = HERE / "png"

SLIDES = [
    "00-opener", "01-why", "02-case-chevy", "03-owasp-list", "03-owasp-moves", "03-risk-map",
    "04-llm01-direct-indirect", "05-llm01", "06-case-remoteli", "07-case-echoleak", "08-gandalf", "08-llm01-tools",
    "09-llm02-flow", "09-llm02", "09-llm02-tools", "10-llm03-flow", "10-llm03", "11-llm03-vet-once", "11-llm03-tools",
    "12-llm04-flow", "12-llm04", "12-llm04-tools", "13-llm05-flow", "13-llm05", "14-case-chatgpt-images", "14-case-chatgpt-images-how", "14-llm05-tools",
    "15-llm06-flow", "15-llm06", "16-case-copilot-vscode", "16-llm06-tools",
    "17-llm07-flow", "17-llm07", "18-case-sydney", "18-llm07-tools",
    "19-llm08-flow", "19-llm08", "20-case-slack", "20-llm08-tools",
    "21-llm09-flow", "21-llm09", "22-case-aircanada", "22-llm09-tools",
    "23-llm10-flow", "23-llm10", "23-llm10-tools",
    "24-gateway", "25-six-controls", "25-controls-matrix", "25-classic-to-ai", "26-case-dpd",
    "27-labs", "28-exercises", "29-practise", "30-close", "31-glossary",
]

BROWSERS = [
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
]

SHELL = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>AI Security · OWASP Top 10 for LLMs</title>
<style>
{css}
</style>
<style>
  html, body {{ width: auto; height: auto; overflow: auto; }}
  @page {{ size: 1920px 1080px; margin: 0; }}
  @media print {{ .page {{ page-break-after: always; break-after: page; }} }}
  @media screen {{
    html, body {{ width: 100vw; height: 100vh; overflow: hidden; background: #0d0e11; }}
    .page {{ position: absolute; left: 50%; top: 50%; display: none; background: var(--bg); transform-origin: center; }}
    .page.on {{ display: block; }}
    .count {{ position: fixed; right: 14px; bottom: 10px; font: 14px Menlo, Consolas, monospace; color: #5b616b; }}
  }}
  @media print {{ .count {{ display: none; }} }}
</style>
</head>
<body>
{pages}

<div class="count" aria-live="polite"></div>
<script>
  const pages = [...document.querySelectorAll('.page')];
  const count = document.querySelector('.count');
  let i = 0;
  const fit = () => {{
    const s = Math.min(innerWidth / 1920, innerHeight / 1080);
    pages.forEach(p => {{ p.style.transform = `translate(-50%, -50%) scale(${{s}})`; }});
  }};
  const go = n => {{
    i = Math.max(0, Math.min(pages.length - 1, n));
    pages.forEach((p, k) => p.classList.toggle('on', k === i));
    count.textContent = `${{i + 1}} / ${{pages.length}}`;
    history.replaceState(null, '', '#' + (i + 1));
  }};
  document.addEventListener('keydown', e => {{
    if (['ArrowRight', 'ArrowDown', 'PageDown', ' '].includes(e.key)) {{ e.preventDefault(); go(i + 1); }}
    else if (['ArrowLeft', 'ArrowUp', 'PageUp'].includes(e.key)) {{ e.preventDefault(); go(i - 1); }}
    else if (e.key === 'Home') go(0);
    else if (e.key === 'End') go(pages.length - 1);
    else if (e.key.toLowerCase() === 'f') document.documentElement.requestFullscreen();
  }});
  addEventListener('resize', fit);
  fit();
  go((parseInt(location.hash.slice(1), 10) || 1) - 1);
</script>
</body>
</html>
"""


def page_of(name):
    html = (HERE / f"{name}.html").read_text(encoding="utf-8")
    m = re.search(r'<div class="page[^"]*">.*</div>\s*</body>', html, re.S)
    if not m:
        sys.exit(f"! {name}.html: no <div class=\"page\"> ... </div> before </body>")
    body = m.group(0)[: m.group(0).rfind("</body>")].rstrip()
    return f"<!-- {name} -->\n{body}"


def browser():
    for b in [os.environ.get("BROWSER", "")] + BROWSERS:
        if b and Path(b).exists():
            return b
    return shutil.which("msedge") or shutil.which("google-chrome") or shutil.which("chromium")


PROFILE = Path(tempfile.gettempdir()) / "ai-security-deck-browser"   # own profile: an open Edge window would otherwise swallow the call


def run(exe, *args):
    subprocess.run([exe, "--headless=new", "--disable-gpu", f"--user-data-dir={PROFILE}", *args], check=False,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120)


def main():
    missing = [s for s in SLIDES if not (HERE / f"{s}.html").exists()]
    if missing:
        sys.exit(f"! missing slides: {', '.join(missing)}")
    css = (HERE / "deck.css").read_text(encoding="utf-8")
    deck = SHELL.format(css=css, pages="\n\n".join(page_of(s) for s in SLIDES))
    OUT_HTML.write_text(deck, encoding="utf-8")
    print(f"{OUT_HTML.name}: {len(SLIDES)} slides, {OUT_HTML.stat().st_size // 1024} KB")

    if "--no-pdf" in sys.argv:
        return
    exe = browser()
    if not exe:
        print("! no Edge or Chrome found (set BROWSER=<path>): skipped the PDF and PNGs")
        return
    PNG.mkdir(exist_ok=True)
    only = [a for a in sys.argv[1:] if not a.startswith("--")]   # e.g. build_deck.py 05-llm01: re-render one PNG
    for s in [s for s in SLIDES if not only or s in only]:
        run(exe, "--hide-scrollbars", "--window-size=1920,1080", f"--screenshot={PNG / (s + '.png')}",
            (HERE / f"{s}.html").as_uri())
    print(f"png/: {len(list(PNG.glob('*.png')))} slides rendered")
    run(exe, "--no-pdf-header-footer", f"--print-to-pdf={OUT_PDF}", OUT_HTML.as_uri())
    if OUT_PDF.exists():
        pages = len(re.findall(rb"/Type\s*/Page[^s]", OUT_PDF.read_bytes()))
        print(f"{OUT_PDF.name}: {pages} pages" + ("" if pages == len(SLIDES) else f"  ! expected {len(SLIDES)}"))
    else:
        print("! the PDF was not written")


if __name__ == "__main__":
    main()
