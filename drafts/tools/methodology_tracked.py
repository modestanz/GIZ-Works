# -*- coding: utf-8 -*-
"""Apply review fixes to F1-D4 Methodology and Evidence Base (v4) as tracked changes.
Usage: python3 -I methodology_tracked.py <unpacked_dir>   (run merge_runs.py on it first)"""
import copy, re, sys
from lxml import etree
d = sys.argv[1]
path = d + "/word/document.xml"
NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
W = "{%s}" % NS
XS = "{http://www.w3.org/XML/1998/namespace}space"
AUTH, DATE = "Claude", "2026-12-01T00:00:00Z"
tree = etree.parse(path); root = tree.getroot(); body = root.find(W + "body")
K = list(body)
# Normalise runs: drop lastRenderedPageBreak hints and join a run's several w:t into one
for r in body.iter(W + "r"):
    for x in r.findall(W + "lastRenderedPageBreak"): r.remove(x)
    ts = r.findall(W + "t")
    if len(ts) > 1 and all(c.tag in (W + "rPr", W + "t") for c in r):
        ts[0].text = "".join(t.text or "" for t in ts); ts[0].set(XS, "preserve")
        for t in ts[1:]: r.remove(t)
tx = lambda e: "".join(x.text or "" for x in e.iter(W + "t"))
_id = [7000]
def nid():
    _id[0] += 1; return str(_id[0])
def mark(tag):
    e = etree.Element(W + tag); e.set(W + "id", nid()); e.set(W + "author", AUTH); e.set(W + "date", DATE); return e

def mkrun(text, rpr, bold=None, hl=False, deleted=False):
    r = etree.Element(W + "r")
    rp = copy.deepcopy(rpr) if rpr is not None else etree.Element(W + "rPr")
    for tag in ("highlight",):
        for x in rp.findall(W + tag): rp.remove(x)
    if bold is not None:
        for tag in ("b", "bCs"):
            for x in rp.findall(W + tag): rp.remove(x)
        if bold:
            rp.insert(0, etree.Element(W + "bCs")); rp.insert(0, etree.Element(W + "b"))
    if hl:
        h = etree.SubElement(rp, W + "highlight"); h.set(W + "val", "yellow")
        # keep schema order: highlight must precede sz/szCs; move sz elements after it
        for tag in ("sz", "szCs"):
            for x in rp.findall(W + tag): rp.remove(x); rp.append(x)
    if len(rp): r.append(rp)
    t = etree.SubElement(r, W + ("delText" if deleted else "t")); t.text = text; t.set(XS, "preserve")
    return r

def ins_runs(text, rpr):
    """Text with **bold** and [confirm ...] (highlighted) segments, wrapped in one w:ins."""
    ins = mark("ins")
    for seg in re.split(r"(\*\*.+?\*\*|\[confirm[^\]]*\])", text):
        if not seg: continue
        if seg.startswith("**"): ins.append(mkrun(seg[2:-2], rpr, bold=True))
        elif seg.startswith("[confirm"): ins.append(mkrun(seg, rpr, bold=False, hl=True))
        else: ins.append(mkrun(seg, rpr, bold=False))
    return ins

def plain_rpr(p):
    for r in p.iter(W + "r"):
        rp = r.find(W + "rPr")
        if rp is None or (rp.find(W + "b") is None and rp.find(W + "highlight") is None):
            return rp
    r = p.find(".//" + W + "r"); return r.find(W + "rPr") if r is not None else None

def replace(p, old, new):
    """Tracked replacement of `old` (inside a single run) with `new`."""
    for r in p.iter(W + "r"):
        t = r.find(W + "t")
        if t is None or not t.text or old not in t.text: continue
        rpr = r.find(W + "rPr")
        before, after = t.text.split(old, 1)
        parent = r.getparent(); idx = parent.index(r); parent.remove(r)
        items = []
        if before: items.append(mkrun(before, rpr))
        dl = mark("del"); dl.append(mkrun(old, rpr, deleted=True)); items.append(dl)
        if new: items.append(ins_runs(new, rpr))
        if after: items.append(mkrun(after, rpr))
        for i, it in enumerate(items): parent.insert(idx + i, it)
        return
    raise KeyError(old)

def delete_run_text(p, text):
    for r in list(p.iter(W + "r")):
        t = r.find(W + "t")
        if t is not None and t.text == text:
            rpr = r.find(W + "rPr"); parent = r.getparent(); idx = parent.index(r); parent.remove(r)
            dl = mark("del"); dl.append(mkrun(text, rpr, deleted=True)); parent.insert(idx, dl); return
    raise KeyError(text)

def append(p, text):
    p.append(ins_runs(text, plain_rpr(p)))

def new_para_after(anchor, template, text):
    p = etree.Element(W + "p")
    ppr = copy.deepcopy(template.find(W + "pPr")) if template.find(W + "pPr") is not None else etree.Element(W + "pPr")
    rp = ppr.find(W + "rPr")
    if rp is None: rp = etree.SubElement(ppr, W + "rPr")
    rp.insert(0, mark("ins")); p.append(ppr)
    p.append(ins_runs(text, plain_rpr(template)))
    anchor.addnext(p); return p

def cell_paras(tr): return [tc.find(W + "p") for tc in tr.findall(W + "tc")]

def new_row_after(tr, texts):
    nr = copy.deepcopy(tr)
    trpr = nr.find(W + "trPr")
    if trpr is None: trpr = etree.Element(W + "trPr"); nr.insert(0, trpr)
    trpr.append(mark("ins"))
    for tc, text in zip(nr.findall(W + "tc"), texts):
        ps = tc.findall(W + "p")
        for extra in ps[1:]: tc.remove(extra)
        p = ps[0]; rpr = None
        rs = p.findall(".//" + W + "r")
        if rs: rpr = rs[0].find(W + "rPr")
        for r in rs: r.getparent().remove(r)
        ppr = p.find(W + "pPr")
        if ppr is None: ppr = etree.Element(W + "pPr"); p.insert(0, ppr)
        prp = ppr.find(W + "rPr")
        if prp is None: prp = etree.SubElement(ppr, W + "rPr")
        prp.insert(0, mark("ins"))
        p.append(ins_runs(text, rpr))
    tr.addnext(nr); return nr

def find_p(start):
    return next(k for k in body if k.tag == W + "p" and tx(k).startswith(start))
def table_after(caption):
    c = find_p(caption); k = c.getnext()
    while k.tag != W + "tbl": k = k.getnext()
    return k
def row(tbl, first): return next(tr for tr in tbl.findall(W + "tr") if tx(tr.find(W + "tc")).strip().startswith(first))
def cell(tr, i): return tr.findall(W + "tc")[i].find(W + "p")

# --- Table A: steps 2 and 4
tA = table_after("Table A:")
append(cell(row(tA, "2. Assess products"), 1), " Record indicative pricing, tenor, ticket size and collateral norms for each product, anchored to each central bank’s policy rate at a stated date.")
append(cell(row(tA, "4. Analyse community"), 1), " Assess the physical and digital infrastructure that supports finance for communities next to protected areas (branches, agents, mobile money, network coverage and USSD).")

# --- Table B: interview and roundtable streams
tB = table_after("Table B:")
rD = row(tB, "D. One-on-one")
replace(cell(rD, 1), "a public MSME agency,", "a public MSME agency, a district council,")
replace(cell(rD, 2), "20 minuted engagements with 17", "21 minuted engagements with 18")
rF = row(tB, "F. Roundtable")
append(cell(rF, 1), " Individual questionnaires and group or table sheets from both mini roundtables, synthesised on 1 December 2026, and three individual MSME interviews at the Maun mini roundtable (Section 3.3).")
append(cell(rF, 2), " [confirm against signed registers]; 17 questionnaires and 6 group sheets (Maun), 19 questionnaires and 3 table-sheet sets (Victoria Falls)")
rB3 = row(tB, "B3.")
replace(cell(rB3, 2), "10 documents", "11 documents")

# --- Section 3.1 and Table C1
p15 = find_p("Table C1 lists the 20 interviews")
replace(p15, "Table C1 lists the 20 interviews", "Table C1 lists the 21 interviews")
replace(p15, "a public MSME agency, a sustainability verifier", "a public MSME agency, a district council, a sustainability verifier")
tC1 = table_after("Table C1:")
last = tC1.findall(W + "tr")[-1]
new_row_after(last, ["Nov [confirm date]", "North West District Council, Botswana (Economic Planner), Maun", "Botswana",
    "Licensing and records of micro-operators; the Council’s possible role in a finance facility [confirm main points]. A second meeting with more Council members is planned."])
p18 = find_p("Records: F5-D8 interview minutes")
replace(p18, "WWF KAZA BNS minutes (draft).", "WWF KAZA BNS minutes (draft); North West District Council interview notes (Maun).")
p22 = find_p("Interview guide prepared but interview not yet recorded")
for r in list(p22.findall(W + "r")):
    t = r.find(W + "t"); rpr = r.find(W + "rPr"); i = p22.index(r); p22.remove(r)
    dl = mark("del"); dl.append(mkrun(t.text, rpr, deleted=True)); p22.insert(i, dl)
p22.append(ins_runs("**Follow-up planned: **The interview with the North West District Council (Economic Planner, Maun) has been held and is listed in Table C1. A second meeting with more Council members is planned, to cover licensing, records of micro-operators and the Council’s possible role in a finance facility [confirm date].", plain_rpr(find_p("Records: F5-D8"))))

# --- Section 3.3: no finance cards; responses being processed; MSME interviews
p26 = find_p("Finance was discussed at three roundtable events")
replace(p26, "were not part of the finance segment reports.", "were not part of the finance segment reports; they were synthesised separately and checked against those reports (see below). Anonymous finance cards were not used at either venue.")
tC3 = table_after("Table C3:")
append(cell(row(tC3, "Victoria Falls mini"), 2), " [confirm against signed register]; 19 questionnaires (10 based in Victoria Falls, 8 in Livingstone, none in Hwange; all registered businesses) and 3 table-sheet sets")
append(cell(row(tC3, "Victoria Falls mini"), 3), " Questionnaires: 17 of 19 would apply for the example no-collateral, buyer-linked loan; collateral the main barrier (10); equipment and vehicles the main use (12); coaching first (14), lending first (0).")
append(cell(row(tC3, "Maun mini"), 2), "; 17 questionnaires (craft and service enterprises, operators and a DMC, support organisations, research; including voices for unregistered women’s groups) and 6 group sheets; plus 3 individual MSME interviews [confirm against signed register]")
append(cell(row(tC3, "Maun mini"), 3), " Questionnaires: coaching and training first (6), finance named as a priority by 1, and last; financial literacy (7); late or 90-day payment (8); simpler applications (6).")
p29 = find_p("Sources: GIZ (2026) Roundtable report")
replace(p29, "Victoria Falls (15 Nov 2026) and Maun (16 Nov 2026).", "Victoria Falls (v3 draft [confirm date]) and Maun (17 Nov 2026); Nyirenda (2026f) questionnaire syntheses and consolidated financial findings, Maun and Victoria Falls (1 Dec 2026).")
new_para_after(p29, p29, "**MSME interviews. **To add the voice of enterprises, three individual MSME interviews were held in the margins of the Maun mini roundtable on 12 November 2026 [confirm value chains, and owners’ sex and year of birth]. They covered funding history, demand for finance and what keeps enterprises from it, and are tagged [KII-MSME]. The revision instructions asked for three to four interviews per Partner State; equivalent interviews in Angola, Namibia, Zambia and Zimbabwe have not yet been held [confirm plan and dates], so enterprise views for those states come from the survey and the roundtables.")
pq = next(k for k in body if k.tag == W + "p" and "MSME interviews. " in "".join(x.text or "" for x in k.iter(W + "t")))
new_para_after(pq, p29, "**Questionnaires and table sheets. **After the events, the individual questionnaires and group or table sheets from both venues were synthesised for the finance workstream: 17 questionnaires and 6 group sheets in Maun, and 19 questionnaires and 3 table-sheet sets in Victoria Falls. The two forms differed: the Victoria Falls form had tick boxes for loan use and for whether the respondent would apply for an example no-collateral, buyer-linked loan, while the Maun form relied on open answers, so Maun counts are lower by design. Results are reported as the number of respondents at each site who raised a theme, not as percentages, and one answer can raise more than one theme. Respondents are not named, because the forms promised combined reporting. The written answers were checked against the finance segment reports based on the recordings. Where they differ, both are reported: for example, rates and tenors proposed by the Victoria Falls groups, the main use of a loan (equipment and vehicles in the tick boxes; market development and trade shows in the recording), and the share of suppliers without a written contract (60% in the questionnaires against 68% said in the room). Partly illegible table-sheet readings are to be checked against the recordings [confirm].")

# --- Section 3.6 and Table C6
p44 = find_p("All except the Univisa entry")
replace(p44, "All except the Univisa entry are cited in the report’s reference list. ", "All are cited in the report’s reference list; the Univisa entry is cited as Business Standard (2024).")
delete_run_text(p44, "[Add the source for the KAZA Univisa and 2024 Livingstone summit statement, which is not yet in the reference list.]")
tC6 = table_after("Table C6:")
corb = next(tr for tr in tC6.findall(W + "tr") if "Cubango-Okavango River Basin Fund: factsheet" in tx(tr))
new_row_after(corb, ["Okavango basin", "World Bank (2026) ‘World Bank Group approves new grant to unlock sustainable finance for the Cubango-Okavango River Basin’, press release, 7 May. worldbank.org (accessed 29 Oct 2026)",
    "USD 10 million GEF grant to capitalise and operationalise the CORB Fund (Section 2.6)."])

# --- Table D
tD = table_after("Table D:")
replace(cell(row(tD, "Botswana"), 2), "6 (CEDA, Agora, GreenLoop, NDB/LEA, ITC ×2)", "8 (CEDA, Agora, GreenLoop, NDB/LEA, NASRIA/BOSRIA, ITC ×2, North West District Council)")
append(cell(row(tD, "Botswana"), 4), " (17 questionnaires); 3 MSME interviews (Nov)")
replace(cell(row(tD, "Zambia"), 4), "Maun RT (Sep)", "Maun RT (Sep); Victoria Falls mini RT (Nov; 8 Livingstone-based questionnaire respondents)")
append(cell(row(tD, "Zimbabwe"), 4), " (10 Victoria Falls-based questionnaire respondents; none from Hwange)")
replace(cell(row(tD, "Zimbabwe"), 2), "6 (SMEDCO ×2, ECGC ×2, Women’s Bank, All Women Connect)", "7 (SMEDCO ×2, ECGC ×2, Women’s Bank, All Women Connect, SADC-DFRC)")
p49 = find_p("Sources: GIZ (2026), Annex Table 76")
replace(p49, "so totals exceed 20. ", "so totals exceed 21.")
delete_run_text(p49, "[Check counts.]")

# --- Table E: MSME interview tag
tE = table_after("Table E:")
kii = next(tr for tr in tE.findall(W + "tr") if tx(tr).startswith("[KII]"))
new_row_after(kii, ["[KII-MSME]", "Individual MSME interview (Maun mini roundtable, November 2026)"])
rt = next(tr for tr in tE.findall(W + "tr") if tx(tr).startswith("[RT]"))
new_row_after(rt, ["[RT-Q]", "Mini roundtable questionnaire or group sheet (number of respondents at the site raising the theme)"])

# --- Section 5
p58 = find_p("Who assigned the ratings.")
replace(p58, "Table 3 and Table 56", "Tables 3, 56 and 57")
append(p58, " [confirm: in V5 only the product-terms tables have a basis column; add one to the partner-institution tables]")
p60 = find_p("Readiness score.")
append(p60, " [confirm: add the sensitivity check to Section 9.2 of the report]")
p64 = find_p("Currency conversions.")
append(p64, " [confirm: the V5 table note uses rates of 10–11 September 2026; align the two]")

# --- Section 6
p66 = find_p("Figures were traced to their original source")
q1 = new_para_after(p66, p66, "Headline informality figures were checked against primary statistics in October 2026. The ZIMSTAT Economic Census 2024–25 (76.1% of establishments informal) and the ZamStats 2022 MSME Finance Survey (95.6% of MSMEs in the informal sector) were confirmed. Angola’s earlier figure of 60%, an association statement, was replaced with INE’s employment survey (about four in five employed people work informally). Botswana’s 84% and the 74% for the Zambezi region could not be confirmed from the primary documents and are graded desk-only until confirmed or replaced.")
new_para_after(q1, p66, "Commencement dates of recent financial-sector laws cited in the report were checked: Botswana Banking Act 2023 (in force 15 August 2025), Namibia’s Financial Institutions and Markets Act and NAMFISA Act (1 May 2026) and Zambia’s Banking and Financial Services Act No. 9 of 2026.")
p72 = find_p("Enterprise-level findings were tested")
replace(p72, "(November 2026).", "(November 2026), through 36 individual questionnaires and 9 group or table sheets checked against the session recordings, and in three individual MSME interviews in Maun.")
new_para_after(p72, p72, "Annex A (stakeholder database) lists every stakeholder named in the report; its “interviewed” column is completed from Tables C1 and C3. The companion Financial Barriers and Opportunities Report and MSME Investment Readiness Assessment draw on the same interviews and survey, and their figures are kept consistent with this report [confirm reconciliation with the Barriers report’s 69-institution contact database].")

# --- Section 7
p75 = find_p("Informal enterprises are under-represented.")
append(p75, " Nobody can currently say how many informal tourism businesses operate in the KAZA components: council records such as hawkers’ licences and trader permits are largely paper-based and have not been included in digitisation or capacity-building programmes. An informal-sector database is reported to be held by LEA in Botswana but was not accessible for this study, and its contents are not reported. The North West District Council interview and the city council input at the roundtables confirmed the central role of councils [confirm which city council]; a second meeting with more Council members is planned. Ministries responsible for local government should consider digitising council registrations, as has been done for company registrars.")
p78 = find_p("Gaps in the interview record.")
replace(p78, "No commercial bank was interviewed in Angola, Namibia or Zimbabwe, and Zambia’s", "Only one commercial bank (FNB Zambia) was interviewed, so commercial banks’ views in the other four Partner States rest on published material, the Roundtable and interviews with DFIs and guarantee schemes. Zambia’s")
new_para_after(p78, p78, "**Limited MSME voice. **Enterprises spoke individually only in three interviews at the Maun mini roundtable; elsewhere their views come from the survey and from group discussion at the roundtables, where businesses may not disclose finance needs in front of competitors. Anonymous finance cards were not used, so the roundtables give no loan amounts or individual repayment capacity. The Victoria Falls questionnaires came only from registered operators in Victoria Falls and Livingstone, none from Hwange or from unregistered businesses; the Maun questionnaires included voices for unregistered women’s groups. Because the two forms differed, counts are not comparable between sites. The Victoria Falls community session (Session 4) table pages were blank, so findings on community payments there rest on the recording alone.")
p81 = find_p("Limited gender and age disaggregation.")
append(p81, " Where data were collected for this study, owners’ sex and year of birth were recorded with consent (year of birth rather than an age band, because youth bands differ between Partner States) [confirm for the three MSME interviews]. The roundtable questionnaires did not ask for respondents’ sex or age [confirm for the Maun form], so roundtable findings cannot be disaggregated.")
new_para_after(p81, p81, "**Access infrastructure not mapped. **No corridor-level mapping of bank branches, agent points or mobile network coverage was found; the infrastructure assessment in Section 8.5 is qualitative.")

# --- Sources
p87 = find_p("Nyirenda, M. (2026a)")
replace(p87, "15 November 2026", "v3 draft [confirm date]")
p88 = find_p("Nyirenda, M. (2026b)")
replace(p88, "16 November 2026", "17 November 2026")
p90 = find_p("Nyirenda, M. (2026d)")
p90e = new_para_after(p90, p90, "Nyirenda, M. (2026e) MSME interview notes, Maun mini roundtable (12 November 2026), and North West District Council interview notes. Unpublished. [confirm]")
new_para_after(p90e, p90, "Nyirenda, M. (2026f) Maun and Victoria Falls Roundtables: Financial Findings from the Questionnaires, with the Maun and Victoria Falls questionnaire syntheses (1 December 2026). KAZA R-NBT Financial Landscape Analysis. Unpublished.")

# --- Figure B after Table B (tracked insertion), if an image path is given
if len(sys.argv) > 2:
    import os, shutil
    img = sys.argv[2]
    os.makedirs(d + "/word/media", exist_ok=True)
    shutil.copy(img, d + "/word/media/figure_b.png")
    RNS = "http://schemas.openxmlformats.org/package/2006/relationships"
    rels_path = d + "/word/_rels/document.xml.rels"
    rels = etree.parse(rels_path); rr = rels.getroot()
    rid = "rIdFigB"
    if not any(x.get("Id") == rid for x in rr):
        e = etree.SubElement(rr, "{%s}Relationship" % RNS); e.set("Id", rid)
        e.set("Type", "http://schemas.openxmlformats.org/officeDocument/2006/relationships/image"); e.set("Target", "media/figure_b.png")
        rels.write(rels_path, xml_declaration=True, encoding="UTF-8", standalone=True)
    ct_path = d + "/[Content_Types].xml"
    ct = etree.parse(ct_path); cr = ct.getroot(); CNS = "http://schemas.openxmlformats.org/package/2006/content-types"
    if not any(x.get("Extension") == "png" for x in cr.findall("{%s}Default" % CNS)):
        e = etree.Element("{%s}Default" % CNS); e.set("Extension", "png"); e.set("ContentType", "image/png"); cr.insert(0, e)
        ct.write(ct_path, xml_declaration=True, encoding="UTF-8", standalone=True)
    WP = "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"
    A = "http://schemas.openxmlformats.org/drawingml/2006/main"
    PIC = "http://schemas.openxmlformats.org/drawingml/2006/picture"
    R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
    cx = 9906 * 635; cy = int(cx * 1000 / 1600)
    def E(ns, tag, parent=None, **at):
        e = etree.SubElement(parent, "{%s}%s" % (ns, tag)) if parent is not None else etree.Element("{%s}%s" % (ns, tag))
        for k, v in at.items(): e.set(k, str(v))
        return e
    tB_cap = find_p("Table B:")
    tB = table_after("Table B:")
    cap = etree.Element(W + "p"); ppr = copy.deepcopy(tB_cap.find(W + "pPr")); rp = ppr.find(W + "rPr")
    if rp is None: rp = etree.SubElement(ppr, W + "rPr")
    rp.insert(0, mark("ins")); cap.append(ppr)
    caprpr = tB_cap.find(W + "r").find(W + "rPr")
    ins = mark("ins"); ins.append(mkrun("Figure B: The evidence base and how it feeds the analysis", caprpr)); cap.append(ins)
    tB.addnext(cap)
    # image paragraph
    ip = etree.Element(W + "p"); ipp = etree.SubElement(ip, W + "pPr"); etree.SubElement(ipp, W + "keepNext")
    jc = etree.SubElement(ipp, W + "jc"); jc.set(W + "val", "center")
    irp = etree.SubElement(ipp, W + "rPr"); irp.append(mark("ins"))
    ins = mark("ins"); run = etree.SubElement(ins, W + "r"); drw = etree.SubElement(run, W + "drawing")
    inl = E(WP, "inline", drw, distT=0, distB=0, distL=0, distR=0)
    E(WP, "extent", inl, cx=cx, cy=cy); E(WP, "effectExtent", inl, l=0, t=0, r=0, b=0)
    E(WP, "docPr", inl, id=901, name="Figure B", descr="Evidence streams A to F with their headline numbers, linked to the analytical steps and report chapters they informed")
    gf = E(WP, "cNvGraphicFramePr", inl); E(A, "graphicFrameLocks", gf, noChangeAspect=1)
    g = E(A, "graphic", inl); gd = E(A, "graphicData", g, uri=PIC); pic = E(PIC, "pic", gd)
    nv = E(PIC, "nvPicPr", pic); E(PIC, "cNvPr", nv, id=0, name="figure_b.png"); E(PIC, "cNvPicPr", nv)
    bf = E(PIC, "blipFill", pic); E(A, "blip", bf, **{"{%s}embed" % R: rid}); st = E(A, "stretch", bf); E(A, "fillRect", st)
    sp = E(PIC, "spPr", pic); xf = E(A, "xfrm", sp); E(A, "off", xf, x=0, y=0); E(A, "ext", xf, cx=cx, cy=cy)
    pg = E(A, "prstGeom", sp, prst="rect"); E(A, "avLst", pg)
    ip.append(ins); cap.addnext(ip)
    note_tpl = find_p("Records: F5-D8 interview minutes")
    new_para_after(ip, note_tpl, "Figure B summarises Table B. Each card gives a stream’s headline number in its own unit, so the numbers are not comparable with one another; each line shows an analytical step the stream informed, with equal weight. Every step draws on several streams, and the synthesis (Chapter 9) draws on all eight.")
    body_tpl = find_p("The analysis combines six evidence streams.")
    docp = new_para_after(tB, body_tpl, "The documentary evidence (streams A to B3 in Figure B) combined a desk review of around 90 published references (July–November 2026), which informs every chapter; documents collected from institutions and regulators, which confirmed product terms, eligibility rules and regulatory positions and captured regional instruments that could support or de-risk lending to tourism MSMEs; and 17 programme and official documents provided by GIZ, some internal or in draft, which framed the analysis, including the programme objectives, KAZA governance and the RTFF design.")
    sp = docp.find(W + "pPr").find(W + "spacing")
    if sp is None:
        sp = etree.Element(W + "spacing"); docp.find(W + "pPr").insert(0, sp)
    sp.set(W + "before", "160")
    p11 = find_p("The analysis combines six evidence streams.")
    append(p11, " Figure B summarises the streams and the analytical steps they informed.")

tree.write(path, xml_declaration=True, encoding="UTF-8", standalone=True)
print("tracked changes applied; last id", _id[0])
