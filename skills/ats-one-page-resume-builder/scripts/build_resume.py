#!/usr/bin/env python3
"""Build a one-page, ATS-friendly PM resume PDF from a JSON file.

Usage:
    python3 build_resume.py resume.json out.pdf [--check] [--preview]

The JSON layout is shown in assets/resume.example.json. Text is plain (write "&" not "&amp;").
The font size starts at 11pt and shrinks by 0.1pt until the content fits one A4 page.
--check prints warnings for the writing rules in references/writing-rules.md.
--preview also writes out.png (a picture of the page) so you can look at the layout.
Needs: pip install reportlab pymupdf, and the Carlito fonts (brew install --cask font-carlito).
"""
import json, os, re, sys, collections
from xml.sax.saxutils import escape

import pymupdf
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

FONT_DIRS = [os.environ.get("CARLITO_DIR"), "~/Library/Fonts", "/Library/Fonts",
             "/Applications/LibreOffice.app/Contents/Resources/fonts/truetype"]
MAX_BULLET_CHARS = 175   # about 1.5 lines at 10pt on A4 with these margins
START_SIZE, MIN_SIZE = 11.0, 9.5
M = 36


def register_fonts():
    folder = next((d for d in (os.path.expanduser(x) for x in FONT_DIRS if x)
                   if os.path.exists(os.path.join(d, "Carlito-Regular.ttf"))), None)
    if folder is None:
        sys.exit("Carlito fonts not found. Run: brew install --cask font-carlito (or set CARLITO_DIR)")
    for name, style in [("C", "Regular"), ("CB", "Bold"), ("CI", "Italic"), ("CBI", "BoldItalic")]:
        pdfmetrics.registerFont(TTFont(name, os.path.join(folder, f"Carlito-{style}.ttf")))
    pdfmetrics.registerFontFamily("C", normal="C", bold="CB", italic="CI", boldItalic="CBI")


def build(data, out, size):
    W = A4[0] - 2 * M
    body = ParagraphStyle("b", fontName="C", fontSize=size, leading=size * 1.18, alignment=4)
    right = ParagraphStyle("r", parent=body, alignment=2, fontName="CB")
    bul = ParagraphStyle("u", parent=body, leftIndent=26, bulletIndent=12, bulletFontName="C", bulletFontSize=size)
    name = ParagraphStyle("n", fontName="C", fontSize=23, leading=26, alignment=1)
    contact = ParagraphStyle("c", parent=body, alignment=1, fontSize=size - 0.3)
    head = ParagraphStyle("h", fontName="C", fontSize=size + 3.6, leading=size + 6, spaceBefore=5, spaceAfter=1.5)
    e_ = escape

    def flat(rows, widths, extra=()):
        t = Table(rows, colWidths=widths)
        t.setStyle(TableStyle([("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                               ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
                               ("VALIGN", (0, 0), (-1, -1), "TOP")] + list(extra)))
        return t

    def row(left, date):
        return flat([[Paragraph(left, body), Paragraph(e_(date), right)]], [W - 120, 120])

    def section(title):
        return Paragraph(f"<u>{e_(title)}</u>", head)

    def bullet(text):
        return Paragraph(e_(text), bul, bulletText="\u2022")

    def link(item):
        if item.get("url"):
            return f'<a href="{item["url"]}" color="#2e75b6">{e_(item["text"])}</a>'
        return e_(item["text"])

    story = [Paragraph(e_(data["name"]), name),
             flat([[Paragraph(" \u25aa ".join(link(i) for i in data["contact"]), contact)]], [W],
                  [("LINEBELOW", (0, 0), (-1, -1), 0.9, "black"), ("BOTTOMPADDING", (0, 0), (-1, -1), 2)]),
             section("Summary"), Paragraph(e_(data["summary"]), body),
             section("Core Competencies")]
    for c in data["competencies"]:
        story.append(Paragraph(f"<b>{e_(c['label'])}:</b> {e_(c['items'])}", bul, bulletText="\u2022"))
    story.append(section("Work Experience"))
    for n, job in enumerate(data["experience"]):
        if n:
            story.append(Spacer(1, 2))
        story.append(row(f"<b>{e_(job['company'])}, {e_(job['location'])}</b> | {e_(job['title'])}", job["dates"]))
        story += [bullet(b) for b in job["bullets"]]
    if data.get("awards"):
        story.append(section("Awards and Achievements"))
        for a in data["awards"]:
            story += [row(f"<b>{e_(a['title'])}</b> | {e_(a['org'])}", a.get("year", "")),
                      Paragraph(e_(a["description"]), body)]
    story.append(section("Education"))
    for ed in data["education"]:
        story += [Paragraph(f"<b><i>{e_(ed['school'])}</i></b>", body), Paragraph(e_(ed["degree"]), body)]
    SimpleDocTemplate(out, pagesize=A4, leftMargin=M - 6, rightMargin=M - 6, topMargin=18, bottomMargin=18,
                      title=f"{data['name']} - Resume").build(story)
    return pymupdf.open(out).page_count


def check(data, size):
    warn = []
    if size < 9.8:
        warn.append(f"Font is {size}pt. Under about 10pt reads as cluttered: cut words, do not shrink further.")
    verbs, nums = collections.Counter(), collections.Counter()
    for job in data["experience"]:
        for b in job["bullets"]:
            if len(b) > MAX_BULLET_CHARS:
                warn.append(f"Bullet over 1.5 lines ({len(b)} chars), split it: {b[:60]}...")
            verbs[b.split()[0].lower()] += 1
            nums.update(re.findall(r"\d[\d,]*\+?%?", b))
    warn += [f"Opening verb repeated {n}x: {v}" for v, n in verbs.items() if n > 1]
    warn += [f"Number repeated {n}x across bullets: {v}" for v, n in nums.items() if n > 1 and len(v) > 1]
    if not any("@" in i["text"] for i in data["contact"]):
        warn.append("No visible email address in the contact line.")
    if len(data["summary"]) > 420:
        warn.append("Summary is long (over about 4 lines). Keep it to 3 or 4.")
    return warn


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(args) != 2:
        sys.exit(__doc__)
    data = json.load(open(args[0]))
    register_fonts()
    size = START_SIZE
    while build(data, args[1], size) > 1:
        size = round(size - 0.1, 1)
        if size < MIN_SIZE:
            sys.exit(f"Does not fit one page at {MIN_SIZE}pt. Cut bullets or words, then rebuild.")
    print(f"Built {args[1]}: 1 page, body {size}pt")
    if "--preview" in sys.argv:
        png = os.path.splitext(args[1])[0] + ".png"
        pymupdf.open(args[1])[0].get_pixmap(dpi=110).save(png)
        print(f"Preview: {png}")
    if "--check" in sys.argv:
        for w in check(data, size) or ["No writing-rule warnings."]:
            print("-", w)


if __name__ == "__main__":
    main()
