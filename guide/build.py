"""Build the guide: join the chapter files in guide/src into one HTML page, then print it to PDF.

Usage (from the repo root):
    python guide/build.py            # HTML + PDF
    python guide/build.py --html     # HTML only

The PDF is printed with Microsoft Edge or Google Chrome in headless mode, which both support
A4 page sizes, page numbers and PDF bookmarks.
"""
import glob
import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "src")
OUT_HTML = os.path.join(HERE, "GenAI_Agentic_AI_Guide.html")
OUT_PDF = os.path.join(HERE, "GenAI_Agentic_AI_Guide.pdf")

BROWSERS = [
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    shutil.which("google-chrome") or "",
    shutil.which("chromium") or "",
]


def build_html():
    with open(os.path.join(HERE, "template.html"), encoding="utf-8") as f:
        template = f.read()
    parts = []
    for path in sorted(glob.glob(os.path.join(SRC, "*.html"))):
        with open(path, encoding="utf-8") as f:
            parts.append(f.read())
    html = template.replace("<!--CONTENT-->", "\n".join(parts))
    with open(OUT_HTML, "w", encoding="utf-8") as f:
        f.write(html)
    print("Wrote", OUT_HTML, f"({len(parts)} chapter files)")


def build_pdf():
    browser = next((b for b in BROWSERS if b and os.path.exists(b)), None)
    if browser is None:
        print("No Edge or Chrome found: open the HTML file in a browser and use Print > Save as PDF.")
        return
    url = "file:///" + OUT_HTML.replace("\\", "/")
    cmd = [browser, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
           "--generate-pdf-document-outline", "--virtual-time-budget=15000",
           f"--print-to-pdf={OUT_PDF}", url]
    subprocess.run(cmd, check=True, timeout=300)
    print("Wrote", OUT_PDF)
    fix_bookmarks()


def fix_bookmarks():
    """Browsers drop the space where a heading wraps onto two lines in PDF bookmarks.
    If pymupdf is installed, restore the original heading text. Optional: skipped otherwise."""
    try:
        import pymupdf
    except ImportError:
        return
    import html as htmllib
    import re
    with open(OUT_HTML, encoding="utf-8") as f:
        page = f.read()
    originals = {}
    for raw in re.findall(r"<h[1-4][^>]*>(.*?)</h[1-4]>", page, flags=re.S):
        text = " ".join(htmllib.unescape(re.sub(r"<[^>]+>", "", raw)).split())
        originals[re.sub(r"\s", "", text)] = text
    doc = pymupdf.open(OUT_PDF)
    toc = doc.get_toc()
    for entry in toc:
        key = re.sub(r"\s", "", entry[1])
        if key in originals:
            entry[1] = originals[key]
    doc.set_toc(toc)
    tmp = OUT_PDF + ".tmp"
    doc.save(tmp, garbage=3, deflate=True)
    doc.close()
    os.replace(tmp, OUT_PDF)
    print("Fixed", len(toc), "bookmarks")


if __name__ == "__main__":
    build_html()
    if "--html" not in sys.argv:
        build_pdf()
