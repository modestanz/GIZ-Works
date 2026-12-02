import re, sys, shutil, os
D = sys.argv[1]  # unpacked docx dir (a copy)
f = os.path.join(D, 'word/document.xml')
s = open(f, encoding='utf8').read()
DATE = '2026-12-02T00:00:00Z'
nid = [9000]
def att():
    nid[0] += 1
    return f'w:id="{nid[0]}" w:author="Claude" w:date="{DATE}"'

body_start = s.find('<w:body>') + len('<w:body>')
pat = re.compile(r'<w:(p|tbl)[ >].*?</w:\1>', re.S)
spans = [(m.start(), m.end()) for m in pat.finditer(s, body_start)]
els = [s[a:b] for a, b in spans]
txt = lambda e: ''.join(re.findall(r'<w:t[^>]*>([^<]*)', e))

# ---------- tracked deletion of a whole paragraph or table ----------
def to_del(x):
    return re.sub(r'<w:t(\s[^>]*)?>', lambda m: '<w:delText' + (m.group(1) or '') + '>', x).replace('</w:t>', '</w:delText>')
tok = re.compile(r'<w:del\b[^>]*[^/]>.*?</w:del>|<w:ins\b[^>]*[^/]>.*?</w:ins>|<w:r[ >].*?</w:r>', re.S)
def del_runs(x):
    def rep(m):
        t = m.group(0)
        if t.startswith('<w:del'): return t
        if t.startswith('<w:ins'):
            return ''  # same author's pending insertion: removed outright, as Word does
        return f'<w:del {att()}>' + to_del(t) + '</w:del>'
    return tok.sub(rep, x)
def del_pmark(p):
    mark = f'<w:del {att()}/>'
    m = re.match(r'(<w:p\b[^>]*>)(<w:pPr>.*?</w:pPr>)?', p, re.S)
    head, ppr = m.group(1), m.group(2)
    rest = p[m.end():]
    if ppr is None:
        ppr = f'<w:pPr><w:rPr>{mark}</w:rPr></w:pPr>'
    elif '<w:rPr>' in ppr:
        ppr = ppr.replace('</w:rPr></w:pPr>', mark + '</w:rPr></w:pPr>')
    else:
        ppr = ppr.replace('</w:pPr>', f'<w:rPr>{mark}</w:rPr></w:pPr>')
    return head + ppr + rest
INS_MARK = re.compile(r'<w:ins w:id="\d+" w:author="Claude" w:date="[^"]*"/>')
def del_par(p):
    if INS_MARK.search(p):  # paragraph itself is a pending insertion by the same author
        p = INS_MARK.sub('', p).replace('<w:rPr></w:rPr>', '')
        if not re.search(r'<w:r[ >]', p):
            return ''
    return del_pmark(p)
def delete_el(e):
    e = del_runs(e)
    e = re.sub(r'<w:p\b[^>]*>.*?</w:p>', lambda m: del_par(m.group(0)), e, flags=re.S)
    if e.startswith('<w:tbl'):
        def row(m):
            r = m.group(0)
            if re.search(r'<w:trPr>(?:(?!</w:trPr>).)*<w:ins ', r, re.S) and not re.search(r'<w:r[ >]', re.sub(r'<w:del\b[^>]*[^/]>.*?</w:del>', '', r, flags=re.S)):
                return ''
            if '<w:trPr>' in r:
                return r.replace('</w:trPr>', f'<w:del {att()}/></w:trPr>', 1)
            if '</w:tblPrEx>' in r:
                return r.replace('</w:tblPrEx>', f'</w:tblPrEx><w:trPr><w:del {att()}/></w:trPr>', 1)
            mm = re.match(r'<w:tr\b[^>]*>', r)
            return r[:mm.end()] + f'<w:trPr><w:del {att()}/></w:trPr>' + r[mm.end():]
        e = re.sub(r'<w:tr\b[^>]*>.*?</w:tr>', row, e, flags=re.S)
    return e

# ---------- tracked insertions ----------
def esc(t): return t.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
BODY_PPR = '<w:spacing w:after="120" w:line="260" w:lineRule="auto"/>'
def run(t, b=False):
    rpr = '<w:rPr><w:b/><w:bCs/></w:rPr>' if b == True else ('<w:rPr><w:highlight w:val="yellow"/></w:rPr>' if b == 'hl' else '')
    return f'<w:r>{rpr}<w:t xml:space="preserve">{esc(t)}</w:t></w:r>'
def ins_par(parts, ppr=BODY_PPR):
    runs = ''.join(run(t, b) for t, b in parts)
    return f'<w:p><w:pPr>{ppr}<w:rPr><w:ins {att()}/></w:rPr></w:pPr><w:ins {att()}>{runs}</w:ins></w:p>'
def ins_caption(t):
    r = f'<w:r><w:rPr><w:b/><w:bCs/><w:color w:val="1F4E3D"/><w:sz w:val="20"/><w:szCs w:val="20"/></w:rPr><w:t xml:space="preserve">{esc(t)}</w:t></w:r>'
    return f'<w:p><w:pPr><w:keepNext/><w:spacing w:before="120" w:after="80"/><w:rPr><w:ins {att()}/></w:rPr></w:pPr><w:ins {att()}>{r}</w:ins></w:p>'
CX = 6126480; CY = round(CX * 1845 / 2496)
def ins_image(rid):
    d = (f'<w:drawing><wp:inline distT="0" distB="0" distL="0" distR="0"><wp:extent cx="{CX}" cy="{CY}"/><wp:effectExtent l="0" t="0" r="0" b="0"/>'
         f'<wp:docPr id="501" name="Figure A" descr="Figure A: the six analytical steps of the Financial Landscape Analysis, from mapping the landscape (Chapters 3–7) to designing mechanisms (Chapter 10)"/>'
         '<wp:cNvGraphicFramePr><a:graphicFrameLocks xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" noChangeAspect="1"/></wp:cNvGraphicFramePr>'
         '<a:graphic xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"><a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture">'
         '<pic:pic xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture"><pic:nvPicPr><pic:cNvPr id="501" name="figA.png"/><pic:cNvPicPr/></pic:nvPicPr>'
         f'<pic:blipFill><a:blip r:embed="{rid}"/><a:stretch><a:fillRect/></a:stretch></pic:blipFill>'
         f'<pic:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{CX}" cy="{CY}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom></pic:spPr></pic:pic></a:graphicData></a:graphic></wp:inline></w:drawing>')
    return f'<w:p><w:pPr><w:spacing w:after="160"/><w:jc w:val="center"/><w:rPr><w:ins {att()}/></w:rPr></w:pPr><w:ins {att()}><w:r>{d}</w:r></w:ins></w:p>'

# ---------- tracked in-run replacement ----------
def track_replace(e, old, new):
    for m in re.finditer(r'<w:r>(<w:rPr>.*?</w:rPr>)?<w:t( xml:space="preserve")?>([^<]*)</w:t></w:r>', e, re.S):
        t = m.group(3)
        if old in t:
            rpr = m.group(1) or ''
            a, b = t.split(old, 1)
            mk = lambda x: f'<w:r>{rpr}<w:t xml:space="preserve">{x}</w:t></w:r>' if x else ''
            rep = (mk(a) + (f'<w:del {att()}><w:r>{rpr}<w:delText xml:space="preserve">{old}</w:delText></w:r></w:del>' if old else '')
                   + f'<w:ins {att()}><w:r>{rpr}<w:t xml:space="preserve">{new}</w:t></w:r></w:ins>' + mk(b))
            return e[:m.start()] + rep + e[m.end():]
    raise SystemExit('not found: ' + old)
def plain_replace(e, old, new):
    assert e.count(old) == 1, old
    return e.replace(old, new)

# ---------- checks on targets ----------
assert txt(els[8]).startswith('Table A') and els[9].startswith('<w:tbl')
assert txt(els[12]).startswith('Table B') and els[13].startswith('<w:tbl')
assert 'lists the 21 interviews' in txt(els[15]) and txt(els[16]).startswith('Table C1:') and els[17].startswith('<w:tbl')
assert txt(els[18]).startswith('Records:') and txt(els[19]).startswith('Table C1b') and els[20].startswith('<w:tbl') and txt(els[21]).startswith('Source: GIZ R-NBT catch-up')

new = list(els)
# Figure A in place of Table A
new[7] = track_replace(els[7], 'The analysis followed six steps.', 'The analysis followed six steps (Figure A).')
new[8] = ins_caption('Figure A: Analytical steps') + ins_image('rId100') + delete_el(els[8])
new[9] = delete_el(els[9])

# Table B as narration
B = [
 [('Published and programme documents. ', True), ('The desk review drew on around 90 published references gathered between July and November 2026: central bank and regulator publications; legislation and policy, including documents collected directly from institutions (Table C4); annual reports and product pages of DFIs, guarantee schemes and banks; statistics-office surveys; the portfolios of DFIs, foundations and impact investors; and academic, grey and press sources. It informs every chapter. Programme documents (the Macro Diagnostic Findings Report V2 and its library of 124 sources, the Regional Roundtable report GM2-D9, the RTFF Finance Lab report, the Partner State consultation packs and the SADC Tourism Value Chain Analysis) frame Chapters 1 and 8–10. GIZ also provided 20 files (17 distinct documents, 2011–2026) on programme design, KAZA institutions, regional and sector policy and Botswana’s visitor statistics (Table C5), used in Chapters 1–2, 4 and 8–10. Eleven KAZA-specific public documents (1994–2026), from the KAZA Treaty to the Conservation Trust Fund and CORB Fund documents and press coverage of the KAZA components (Table C6), are used in Chapters 2 and 9.', False)],
 [('Enterprise survey. ', True), ('On the demand side, the Macro Diagnostic MSME Enterprise Readiness survey provided 106 valid responses (August–October 2026; export of 6 October) on registration status, finance sought and obtained, buyer links, savings-group membership and finance needs. It underpins Chapter 8 and the demand side of Chapters 9 and 10.', False)],
 [('Interviews. ', True), ('Institution-level evidence comes from 21 minuted interviews and meetings with 18 organisations or groups, held for this analysis between August and November 2026 (Section 3.1); they inform Chapters 3–7 and 9–10. The Macro Diagnostic’s 66 engagements with government, operators, associations, community bodies and programme partners, and its Partner State roadmap calls (July–October 2026), largely share these finance interviews and add four finance-relevant ones (Section 3.2); they support the ratings in Chapters 3–7 and Chapters 9–10.', False)],
 [('Roundtables. ', True), ('Three roundtable events tested the emerging findings (Table C3): the KAZA Regional Roundtable and RTFF Finance Implementation Lab in Maun (22–24 September 2026; 113 participants) with post-Roundtable follow-ups, and the finance segments of the Victoria Falls (10 November; about 24–27 participants) and Maun (12 November; about 20) mini roundtables ', False), ('[confirm against signed registers]', 'hl'), ('. Their 36 questionnaires (17 in Maun, 19 in Victoria Falls) and 9 group or table sheets, synthesised on 1 December 2026, and three individual MSME interviews in Maun (Section 3.3) inform Chapters 8–10.', False)],
]
new[12] = ''.join(ins_par(p) for p in B) + delete_el(els[12])
new[13] = delete_el(els[13])

# Tables C1 and C1b as one paragraph
C1 = [('Between August and November 2026 the Financial Landscape Analysis team held and minuted 21 interviews and meetings with 18 organisations or groups, covering all five Partner States and the regional level: development finance institutions, guarantee schemes, commercial and microfinance banks, a public MSME agency, a district council, a sustainability verifier, river-basin and conservation-finance bodies and a grant programme (F5-D8 interview minutes, post-Roundtable follow-up summaries and meeting minutes). Their main point is consistent: finance that could reach tourism MSMEs exists in every Partner State, but little of it reaches tourism today (tourism takes about 4% of NASRIA’s guarantees, Agora Microfinance has no tourism clients and DBN’s Zambezi and Kavango portfolio is mostly construction), because enterprises lack collateral, registration and repayment terms that follow the season. Lenders are willing to adapt, through seasonal repayment holidays, scored credit and value-chain or group lending, if risk is shared through guarantees or first loss, and they advise channelling pilot funds through institutions with a track record rather than lending directly. A further short exchange with the TUI Care Foundation, recorded only in GIZ catch-up notes, is used as context and not as evidence for ratings: GIZ, not TUI, produces the RTFF pipeline, and TUI’s only stated entry requirement is a formally registered business.', False)]
new[15] = ins_par(C1) + delete_el(els[15])
for i in range(16, 22):
    new[i] = delete_el(els[i])

# references to Table C1 elsewhere
new[22] = plain_replace(els[22], 'has been held and is listed in Table C1.', 'has been held and is among the interviews above.')
e = track_replace(els[24], 'are the interviews in Table C1', 'are the interviews described in Section 3.1')
new[24] = track_replace(e, 'not in Table C1:', 'not among them:')
new[51] = track_replace(els[51], 'Tables C1 and C3.', 'Section 3.1 and Table C3.')
new[77] = plain_replace(els[77], 'completed from Tables C1 and C3.', 'completed from the interview records (Section 3.1) and Table C3.')

out = s[:spans[0][0]]
for k, (a, b) in enumerate(spans):
    out += new[k] + s[b:spans[k + 1][0] if k + 1 < len(spans) else len(s)]
open(f, 'w', encoding='utf8').write(out)

# image part, relationship, content type
shutil.copy(sys.argv[2], os.path.join(D, 'word/media/figA.png')) if os.path.isdir(os.path.join(D, 'word/media')) else (os.makedirs(os.path.join(D, 'word/media')), shutil.copy(sys.argv[2], os.path.join(D, 'word/media/figA.png')))
r = os.path.join(D, 'word/_rels/document.xml.rels'); rs = open(r, encoding='utf8').read()
rs = rs.replace('</Relationships>', '<Relationship Id="rId100" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" Target="media/figA.png"/></Relationships>')
open(r, 'w', encoding='utf8').write(rs)
c = os.path.join(D, '[Content_Types].xml'); cs = open(c, encoding='utf8').read()
if 'Extension="png"' not in cs:
    cs = cs.replace('<Default Extension="xml"', '<Default Extension="png" ContentType="image/png"/><Default Extension="xml"')
open(c, 'w', encoding='utf8').write(cs)
print('done, last id', nid[0])
