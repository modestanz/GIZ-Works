# -*- coding: utf-8 -*-
"""Combined depiction of Table B: stream cards with headline numbers (each in its own unit)
linked to the analytical steps and chapters they informed (equal-weight links)."""
import sys
from xml.sax.saxutils import escape as esc
out = sys.argv[1]
DOC, PRI = "#257de0", "#f47230"
TXT, TXT2 = "#191919", "#666666"
F = "font-family='Liberation Serif, Times New Roman, serif'"
streams = [  # code, name, number, unit, colour
 ("A", "Desk review", "~90", "published references", DOC),
 ("B1", "Programme documents", "124", "sources in the Macro Diagnostic library", DOC),
 ("B2", "Official GIZ sources", "17", "documents (20 files), dated 2011–2026", DOC),
 ("B3", "KAZA public documents", "11", "documents, dated 1994–2026", DOC),
 ("C", "MSME survey", "106", "valid responses (Aug–Oct 2026)", PRI),
 ("D", "Interviews for this analysis", "21", "minuted interviews, 18 organisations", PRI),
 ("E", "Macro Diagnostic interviews", "66", "engagements (4 finance ones not in D)", PRI),
 ("F", "Roundtables", "113 + 36", "participants (Sep) + questionnaires (Nov)", PRI),
]
steps = [("ctx", "Context and framing", "Chapters 1–2"),
         ("s13", "Steps 1–3: map the landscape; rate products and institutions", "Chapters 3–7"),
         ("s4", "Step 4: community and informal finance", "Chapter 8"),
         ("s5", "Step 5: synthesis and readiness score", "Chapter 9"),
         ("s6", "Step 6: mechanisms and next steps", "Chapter 10")]
used = {"A": {"ctx", "s13", "s4", "s5", "s6"}, "B1": {"ctx", "s4", "s5", "s6"}, "B2": {"ctx", "s13", "s4", "s5", "s6"}, "B3": {"ctx", "s5"},
        "C": {"s4", "s5", "s6"}, "D": {"s13", "s5", "s6"}, "E": {"s13", "s5", "s6"}, "F": {"s4", "s5", "s6"}}
W, H = 1600, 1000
LX, LW, RX, RW = 50, 520, 1030, 520
sy0, srh, ch = 140, 96, 84          # stream card rows
ty0, trh = 170, 150                 # step rows
s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>", f"<rect width='{W}' height='{H}' fill='#ffffff'/>",
     f"<text x='{LX}' y='44' {F} font-size='26' font-weight='bold' fill='{TXT}'>The evidence base and how it feeds the analysis</text>",
     f"<rect x='{LX}' y='64' width='16' height='16' rx='3' fill='{DOC}'/><text x='{LX+24}' y='78' {F} font-size='18' fill='{TXT}'>Documents and published sources</text>",
     f"<rect x='{LX+330}' y='64' width='16' height='16' rx='3' fill='{PRI}'/><text x='{LX+354}' y='78' {F} font-size='18' fill='{TXT}'>Primary data</text>",
     f"<text x='{LX}' y='{sy0-14}' {F} font-size='17' font-weight='bold' fill='{TXT2}'>EVIDENCE STREAM AND SCALE (EACH IN ITS OWN UNIT)</text>",
     f"<text x='{RX}' y='{sy0-14}' {F} font-size='17' font-weight='bold' fill='{TXT2}'>ANALYTICAL STEP AND REPORT CHAPTERS</text>"]
spos = {c: sy0 + i * srh + ch / 2 for i, (c, *_ ) in enumerate(streams)}
tpos = {k: ty0 + i * trh + 45 for i, (k, _, _) in enumerate(steps)}
for code, _, _, _, col in streams:
    for k in used[code]:
        x1, y1, x2, y2 = LX + LW, spos[code], RX, tpos[k]
        s.append(f"<path d='M{x1},{y1} C{x1+240},{y1} {x2-240},{y2} {x2},{y2}' fill='none' stroke='{col}' stroke-opacity='0.45' stroke-width='2'/>")
for code, name, num, unit, col in streams:
    y = spos[code]; top = y - ch / 2
    s.append(f"<rect x='{LX}' y='{top}' width='{LW}' height='{ch}' rx='8' fill='#f6f6f6'/><rect x='{LX}' y='{top}' width='6' height='{ch}' fill='{col}'/>")
    s.append(f"<text x='{LX+22}' y='{top+32}' {F} font-size='20' fill='{TXT}'><tspan font-weight='bold'>{code}</tspan>  {esc(name)}</text>")
    s.append(f"<text x='{LX+22}' y='{top+66}' {F} font-size='17' fill='{TXT2}'>{esc(unit)}</text>")
    s.append(f"<text x='{LX+LW-22}' y='{top+56}' {F} font-size='40' font-weight='bold' fill='{TXT}' text-anchor='end'>{esc(num)}</text>")
    s.append(f"<circle cx='{LX+LW}' cy='{y}' r='5' fill='{col}'/>")
for k, name, chp in steps:
    y = tpos[k]; n = sum(1 for c in used if k in used[c])
    s.append(f"<rect x='{RX}' y='{y-45}' width='{RW}' height='90' rx='8' fill='#f6f6f6'/>")
    words = name.split(": ")
    if len(words) == 2:
        s.append(f"<text x='{RX+20}' y='{y-14}' {F} font-size='19' font-weight='bold' fill='{TXT}'>{esc(words[0])}</text>")
        s.append(f"<text x='{RX+20}' y='{y+11}' {F} font-size='18' fill='{TXT}'>{esc(words[1])}</text>")
    else:
        s.append(f"<text x='{RX+20}' y='{y+0}' {F} font-size='19' font-weight='bold' fill='{TXT}'>{esc(name)}</text>")
    s.append(f"<text x='{RX+20}' y='{y+35}' {F} font-size='16' fill='{TXT2}'>{esc(chp)} · informed by {n} of 8 streams</text>")
    s.append(f"<circle cx='{RX}' cy='{y}' r='5' fill='{TXT2}'/>")
yb = sy0 + srh * len(streams) + 20
s.append(f"<text x='{LX}' y='{yb}' {F} font-size='16' fill='{TXT2}'>Numbers are counted in different units and are not comparable with one another. Each line shows that a stream informed a step (from the chapters listed in Table B);</text>")
s.append(f"<text x='{LX}' y='{yb+22}' {F} font-size='16' fill='{TXT2}'>lines have equal weight and do not show how much evidence a stream contributed. F also includes 9 group sheets and 3 individual MSME interviews (November 2026).</text>")
s.append(f"<text x='{LX}' y='{yb+50}' {F} font-size='16' fill='{TXT2}'>Source: F1-D4 Methodology and Evidence Base, Tables A and B (version 5, with tracked updates of December 2026).</text>")
s.append("</svg>")
open(out, "w", encoding="utf-8").write("\n".join(s))
print("ok")
