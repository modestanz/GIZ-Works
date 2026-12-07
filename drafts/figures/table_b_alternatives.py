# -*- coding: utf-8 -*-
"""Two alternative depictions of Table B (F1-D4 Methodology and Evidence Base):
 (1) key-number tiles - each stream's headline number in its own unit;
 (2) flow diagram - which analytical steps each stream informed (equal-weight links, no size encoding)."""
import sys
from xml.sax.saxutils import escape as esc
outdir = sys.argv[1]
DOC, PRI = "#257de0", "#f47230"
TXT, TXT2 = "#191919", "#666666"
F = "font-family='Liberation Serif, Times New Roman, serif'"

# ---------------------------------------------------------------- (1) tiles
tiles = [  # stream, number, unit line, detail, colour
 ("A", "~90", "published references", "Desk review, Jul–Nov 2026", DOC),
 ("B1", "124", "sources in the Macro Diagnostic library", "Programme documents", DOC),
 ("B2", "17", "official documents from GIZ", "20 files, dated 2011–2026", DOC),
 ("B3", "11", "KAZA-specific public documents", "Dated 1994–2026", DOC),
 ("C", "106", "MSME survey responses", "Aug–Oct 2026 (6 Oct export)", PRI),
 ("D", "21", "minuted interviews", "with 18 organisations, Aug–Nov 2026", PRI),
 ("E", "66", "Macro Diagnostic engagements", "4 finance-relevant ones not in D", PRI),
 ("F", "113", "Regional Roundtable participants", "Maun, 22–24 Sep 2026", PRI),
 ("F", "36", "mini roundtable questionnaires", "+ 9 group sheets; 3 interviews (Nov)", PRI),
]
W, H = 1600, 640
TW, TH, GAP, X0 = 360, 200, 24, 40
s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>", f"<rect width='{W}' height='{H}' fill='#ffffff'/>",
     f"<text x='{X0}' y='44' {F} font-size='26' font-weight='bold' fill='{TXT}'>The evidence base in numbers</text>",
     f"<text x='{X0}' y='76' {F} font-size='18' fill='{TXT2}'>Each figure is counted in its own unit, so tiles are not comparable with one another.</text>"]
def band(label, col, items, y):
    s.append(f"<rect x='{X0}' y='{y}' width='6' height='{TH+30}' fill='{col}'/>")
    s.append(f"<text x='{X0+18}' y='{y+20}' {F} font-size='18' font-weight='bold' fill='{TXT2}'>{esc(label.upper())}</text>")
    for i, (code, num, unit, detail, c) in enumerate(items):
        x = X0 + 18 + i * (TW + GAP); yy = y + 34
        s.append(f"<rect x='{x}' y='{yy}' width='{TW}' height='{TH-34}' rx='8' fill='#f6f6f6'/>")
        s.append(f"<rect x='{x}' y='{yy}' width='{TW}' height='5' rx='2' fill='{c}'/>")
        s.append(f"<text x='{x+18}' y='{yy+36}' {F} font-size='17' font-weight='bold' fill='{TXT2}'>Stream {code}</text>")
        s.append(f"<text x='{x+18}' y='{yy+92}' {F} font-size='52' font-weight='bold' fill='{TXT}'>{esc(num)}</text>")
        s.append(f"<text x='{x+18}' y='{yy+120}' {F} font-size='18' fill='{TXT}'>{esc(unit)}</text>")
        s.append(f"<text x='{x+18}' y='{yy+146}' {F} font-size='15' fill='{TXT2}'>{esc(detail)}</text>")
band("Documents and published sources", DOC, tiles[:4], 100)
# primary band: 5 tiles -> narrower tiles
TW = 278
band("Primary data: survey, interviews and roundtables", PRI, tiles[4:], 100 + TH + 50)
s.append(f"<text x='{X0}' y='{H-20}' {F} font-size='16' fill='{TXT2}'>Source: F1-D4 Methodology and Evidence Base, Table B (version 5, with tracked updates of December 2026).</text>")
s.append("</svg>")
open(outdir + "/Table_B_Key_Numbers.svg", "w", encoding="utf-8").write("\n".join(s))

# ---------------------------------------------------------------- (2) flow diagram
streams = [("A", "Desk review", DOC), ("B1", "Programme documents", DOC), ("B2", "Official GIZ sources", DOC), ("B3", "KAZA public documents", DOC),
           ("C", "MSME survey", PRI), ("D", "Interviews (this analysis)", PRI), ("E", "Macro Diagnostic interviews", PRI), ("F", "Roundtables", PRI)]
steps = [("ctx", "Context and framing", "Chapters 1–2"),
         ("s13", "Steps 1–3: map the landscape; rate products and institutions", "Chapters 3–7"),
         ("s4", "Step 4: community and informal finance", "Chapter 8"),
         ("s5", "Step 5: synthesis and readiness score", "Chapter 9"),
         ("s6", "Step 6: mechanisms and next steps", "Chapter 10")]
# chapter use from Table B, mapped to steps
used = {"A": {"ctx", "s13", "s4", "s5", "s6"}, "B1": {"ctx", "s4", "s5", "s6"}, "B2": {"ctx", "s13", "s4", "s5", "s6"}, "B3": {"ctx", "s5"},
        "C": {"s4", "s5", "s6"}, "D": {"s13", "s5", "s6"}, "E": {"s13", "s5", "s6"}, "F": {"s4", "s5", "s6"}}
W, H = 1600, 820
LX, LW, RX, RW = 60, 380, 1000, 540
sy0, srh = 130, 76
ty0, trh = 150, 120
s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>", f"<rect width='{W}' height='{H}' fill='#ffffff'/>",
     f"<text x='{LX}' y='44' {F} font-size='26' font-weight='bold' fill='{TXT}'>How the evidence streams feed the analysis</text>",
     f"<rect x='{LX}' y='64' width='16' height='16' rx='3' fill='{DOC}'/><text x='{LX+24}' y='78' {F} font-size='18' fill='{TXT}'>Documents and published sources</text>",
     f"<rect x='{LX+330}' y='64' width='16' height='16' rx='3' fill='{PRI}'/><text x='{LX+354}' y='78' {F} font-size='18' fill='{TXT}'>Primary data</text>",
     f"<text x='{LX}' y='{sy0-14}' {F} font-size='17' font-weight='bold' fill='{TXT2}'>EVIDENCE STREAM</text>",
     f"<text x='{RX}' y='{sy0-14}' {F} font-size='17' font-weight='bold' fill='{TXT2}'>ANALYTICAL STEP AND REPORT CHAPTERS</text>"]
spos = {c: sy0 + i * srh + 28 for i, (c, _, _) in enumerate(streams)}
tpos = {k: ty0 + i * trh + 40 for i, (k, _, _) in enumerate(steps)}
links = []
for code, _, col in streams:
    for k in used[code]:
        x1, y1, x2, y2 = LX + LW, spos[code], RX, tpos[k]
        links.append(f"<path d='M{x1},{y1} C{x1+260},{y1} {x2-260},{y2} {x2},{y2}' fill='none' stroke='{col}' stroke-opacity='0.45' stroke-width='2'/>")
s += links
for code, name, col in streams:
    y = spos[code]
    s.append(f"<rect x='{LX}' y='{y-24}' width='{LW}' height='48' rx='6' fill='#f6f6f6'/><rect x='{LX}' y='{y-24}' width='6' height='48' fill='{col}'/>")
    s.append(f"<text x='{LX+20}' y='{y+7}' {F} font-size='20' fill='{TXT}'><tspan font-weight='bold'>{code}</tspan>  {esc(name)}</text>")
    s.append(f"<circle cx='{LX+LW}' cy='{y}' r='5' fill='{col}'/>")
for k, name, ch in steps:
    y = tpos[k]; n = sum(1 for c in used if k in used[c])
    s.append(f"<rect x='{RX}' y='{y-40}' width='{RW}' height='80' rx='6' fill='#f6f6f6'/>")
    s.append(f"<text x='{RX+20}' y='{y-8}' {F} font-size='19' font-weight='bold' fill='{TXT}'>{esc(name)}</text>")
    s.append(f"<text x='{RX+20}' y='{y+20}' {F} font-size='16' fill='{TXT2}'>{esc(ch)} · informed by {n} of 8 streams</text>")
s.append(f"<text x='{LX}' y='{H-48}' {F} font-size='16' fill='{TXT2}'>Each line shows that a stream informed a step (from the chapters listed in Table B). Lines have equal weight: they do not show how much evidence a stream contributed.</text>")
s.append(f"<text x='{LX}' y='{H-24}' {F} font-size='16' fill='{TXT2}'>Source: F1-D4 Methodology and Evidence Base, Tables A and B (version 5, with tracked updates of December 2026).</text>")
s.append("</svg>")
open(outdir + "/Table_B_Flow.svg", "w", encoding="utf-8").write("\n".join(s))
print("ok")
