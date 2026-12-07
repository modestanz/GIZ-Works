# -*- coding: utf-8 -*-
"""Evidence map for Table B of the F1-D4 Methodology and Evidence Base: when each stream
was collected (timeline) and which report chapters it fed (matrix). Scale is printed as
text, not drawn, because the streams are counted in different units."""
import datetime as dt, sys
from xml.sax.saxutils import escape as esc
out = sys.argv[1]
DOC, PRI = "#257de0", "#f47230"            # categorical slots 1-2 (validated light pair)
TXT, TXT2, GRID = "#191919", "#666666", "#e3e3e3"
streams = [  # code, name, scale, kind, (start, end) or None, period note, chapters, events
 ("A", "Desk review of published sources", "About 90 references in the report", DOC, ("2026-07-01", "2026-11-30"), None, range(1, 11), []),
 ("B1", "Programme documents", "Macro Diagnostic library of 124 sources", DOC, ("2026-07-01", "2026-10-31"), None, [1, 8, 9, 10], []),
 ("B2", "Official sources provided by GIZ", "20 files (17 distinct documents)", DOC, None, "Documents dated 2011–2026", [1, 2, 4, 8, 9, 10], []),
 ("B3", "KAZA-specific public documents", "11 documents", DOC, None, "Documents dated 1994–2026", [2, 9], []),
 ("C", "Macro Diagnostic MSME survey", "106 valid responses (6 Oct 2026 export)", PRI, ("2026-08-01", "2026-10-06"), None, [8, 9, 10], []),
 ("D", "Interviews for this analysis", "21 minuted interviews with 18 organisations", PRI, ("2026-08-03", "2026-11-30"), None, [3, 4, 5, 6, 7, 9, 10], []),
 ("E", "Macro Diagnostic interviews", "66 engagements (4 finance-relevant ones not in D)", PRI, ("2026-07-01", "2026-10-31"), None, [3, 4, 5, 6, 7, 9, 10], []),
 ("F", "Roundtable engagements", "113 participants (Sep); 36 questionnaires, 9 group sheets and 3 MSME interviews (Nov)", PRI, None, None, [8, 9, 10],
  [("2026-09-23", "Regional Roundtable, Maun"), ("2026-11-10", "Victoria Falls"), ("2026-11-12", "Maun")]),
]
W, H = 1600, 760
L0, TL0, TL1, M0 = 24, 600, 1100, 1140      # label col, timeline x-range, matrix start
MW = 44                                      # matrix column width
Y0, RH = 168, 64
d0, d1 = dt.date(2026, 7, 1), dt.date(2026, 12, 1)
def x(d):
    d = dt.date.fromisoformat(d) if isinstance(d, str) else d
    return TL0 + (d - d0).days / (d1 - d0).days * (TL1 - TL0)
F = "font-family='Liberation Serif, Times New Roman, serif'"
s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>",
     f"<rect width='{W}' height='{H}' fill='#ffffff'/>",
     f"<text x='{L0}' y='40' {F} font-size='26' font-weight='bold' fill='{TXT}'>Evidence streams: when they were collected and which chapters they informed</text>",
     # legend (identity never colour-alone: every row is also labelled by name)
     f"<rect x='{L0}' y='62' width='16' height='16' rx='3' fill='{DOC}'/><text x='{L0+24}' y='76' {F} font-size='19' fill='{TXT}'>Documents and published sources (A–B3)</text>",
     f"<rect x='{L0+400}' y='62' width='16' height='16' rx='3' fill='{PRI}'/><text x='{L0+424}' y='76' {F} font-size='19' fill='{TXT}'>Primary data: survey, interviews and roundtables (C–F)</text>",
     f"<text x='{L0}' y='{Y0-30}' {F} font-size='18' font-weight='bold' fill='{TXT2}'>STREAM AND SCALE</text>",
     f"<text x='{TL0}' y='{Y0-30}' {F} font-size='18' font-weight='bold' fill='{TXT2}'>PERIOD OF COLLECTION, 2026</text>",
     f"<text x='{M0}' y='{Y0-30}' {F} font-size='18' font-weight='bold' fill='{TXT2}'>REPORT CHAPTERS INFORMED</text>"]
# month grid and labels
for i, m in enumerate(["Jul", "Aug", "Sep", "Oct", "Nov"]):
    mx = x(dt.date(2026, 7 + i, 1)); nx = x(dt.date(2026, 8 + i, 1))
    s.append(f"<line x1='{mx:.1f}' y1='{Y0-14}' x2='{mx:.1f}' y2='{Y0+RH*len(streams)-10}' stroke='{GRID}' stroke-width='1'/>")
    s.append(f"<text x='{(mx+nx)/2:.1f}' y='{Y0-8}' {F} font-size='17' fill='{TXT2}' text-anchor='middle'>{m}</text>")
s.append(f"<line x1='{TL1}' y1='{Y0-14}' x2='{TL1}' y2='{Y0+RH*len(streams)-10}' stroke='{GRID}' stroke-width='1'/>")
for c in range(1, 11):
    cx = M0 + (c - 0.5) * MW
    s.append(f"<text x='{cx:.1f}' y='{Y0-8}' {F} font-size='17' fill='{TXT2}' text-anchor='middle'>{c}</text>")
for i, (code, name, scale, col, span, note, chs, ev) in enumerate(streams):
    yc = Y0 + i * RH + RH / 2
    if i % 2 == 0:
        s.append(f"<rect x='{L0-8}' y='{yc-RH/2+2:.1f}' width='{W-2*L0+16}' height='{RH-4}' fill='#f6f6f6'/>")
    s.append(f"<text x='{L0}' y='{yc-5:.1f}' {F} font-size='20' fill='{TXT}'><tspan font-weight='bold'>{code}</tspan>  {esc(name)}</text>")
    s.append(f"<text x='{L0}' y='{yc+19:.1f}' {F} font-size='16' fill='{TXT2}'>{esc(scale)}</text>")
    if span:
        a, b = x(span[0]), x(span[1])
        s.append(f"<rect x='{a:.1f}' y='{yc-8:.1f}' width='{b-a:.1f}' height='16' rx='4' fill='{col}'/>")
    if note:
        s.append(f"<text x='{TL0+6}' y='{yc+6:.1f}' {F} font-size='17' font-style='italic' fill='{TXT2}'>{esc(note)}; drawn on throughout</text>")
    if ev:  # Regional Roundtable (22-24 Sep) as a marker; the two mini roundtables (10 and 12 Nov) as one short pill
        sx = x("2026-09-23")
        s.append(f"<circle cx='{sx:.1f}' cy='{yc+2:.1f}' r='8' fill='{col}' stroke='#ffffff' stroke-width='2'/>")
        s.append(f"<text x='{sx:.1f}' y='{yc-12:.1f}' {F} font-size='15' fill='{TXT2}' text-anchor='middle'>Regional Roundtable, Maun (22–24 Sep)</text>")
        a, b = x("2026-11-10"), x("2026-11-12")
        s.append(f"<rect x='{a-7:.1f}' y='{yc-6:.1f}' width='{b-a+14:.1f}' height='16' rx='8' fill='{col}' stroke='#ffffff' stroke-width='2'/>")
        s.append(f"<text x='{TL1-4}' y='{yc+28:.1f}' {F} font-size='15' fill='{TXT2}' text-anchor='end'>Mini roundtables: Victoria Falls (10 Nov), Maun (12 Nov)</text>")
    for c in range(1, 11):
        cx = M0 + (c - 0.5) * MW
        if c in chs:
            s.append(f"<circle cx='{cx:.1f}' cy='{yc:.1f}' r='9' fill='{col}'/>")
        else:
            s.append(f"<circle cx='{cx:.1f}' cy='{yc:.1f}' r='3' fill='#c8c8c8'/>")
yb = Y0 + RH * len(streams) + 22
s.append(f"<text x='{L0}' y='{yb}' {F} font-size='16' fill='{TXT2}'>Scale is printed rather than drawn because the streams are counted in different units (references, documents, responses, interviews, participants).</text>")
s.append(f"<text x='{L0}' y='{yb+24}' {F} font-size='16' fill='{TXT2}'>Chapters: 1 Introduction · 2 Regional context · 3–7 Country chapters · 8 Communities next to protected areas · 9 Synthesis · 10 Recommendations.</text>")
s.append(f"<text x='{L0}' y='{yb+48}' {F} font-size='16' fill='{TXT2}'>Source: F1-D4 Methodology and Evidence Base, Table B (version 5, with tracked updates of December 2026).</text>")
s.append("</svg>")
open(out, "w", encoding="utf-8").write("\n".join(s))
print("wrote", out)
