import re, html, sys
src, outdir = sys.argv[1], sys.argv[2]
x=open(src+'/word/document.xml').read()
paras=re.findall(r'<w:p[ >](?:(?!</w:p>).)*?</w:p>',x,flags=re.S)
def para(t):
    runs=[]
    for k,s in enumerate(re.split(r'(\*\*[^*]+\*\*)',t)):
        if not s: continue
        b=s.startswith('**'); s=s.strip('*') if b else s
        runs.append(f'<w:r>{"<w:rPr><w:b/><w:bCs/></w:rPr>" if b else ""}<w:t xml:space="preserve">{html.escape(s,quote=False)}</w:t></w:r>')
    return '<w:p><w:pPr><w:jc w:val="both"/></w:pPr>'+''.join(runs)+'</w:p>'
N2=["**Reading Figure 2.** None of the seven components is ready to proceed on its own. Five are partly ready: the designs are complete and what remains is practical set-up, namely contracting conveners and drafting the readiness diagnostic and supply MOU (1.2.1), securing partner commitments and a first-loss budget line (1.2.3), developing the RTFF pilot plan with the TUI Care Foundation, collecting the three baselines and agreeing indicator ownership (M&E), and formalising co-learning and co-financing (strategic partnerships). Two are not ready because they wait on decisions: the grant facility needs its envelope and lot split, and governance needs roundtable validation and the Oversight Committee sitting. These two are therefore the critical path; once they move, most outstanding items in the other components can proceed in parallel."]
N3=["**Reading Figure 3.** Three decisions taken during the assignment set the direction: keep the two grant lots, present the RTFF as one option among several and work through existing national institutions. The five Oversight Committee decisions turn that direction into commitments; Decisions 3 and 4 unlock the grant facility and risk-sharing, and Decision 5 opens the term-sheet talks that season one needs by May 2027. The open questions sit with other decision-makers, chiefly the KAZA Secretariat, GIZ, the funders and the TUI Care Foundation, and should be followed up in parallel rather than wait for the Committee."]
N5=["**Reading Figure 5.** Figure 5 looks beyond the national institutions in Figure 4 to the partners that can sustain the RTFF and the other mechanisms after the pilot, and to the conversations GIZ takes over. None is yet committed, and most are at an early stage: the KAZA Conservation Trust Fund is still being designed, with its structure expected around early 2028; ITC’s grant framework awaits approval; WWF’s bank structures are in progress; and SADC-DFRC’s official position is awaited.",
    "Three conversations matter most in the first 100 days: the meeting with ITC’s grant office on matching grants to RTFF loans, the SFC’s proposed working direction and letter of intent on joint learning, and a regional home for the RTFF with the KAZA Secretariat. A common thread runs through all of them: one referral register and one joint space for EU-funded projects in KAZA would avoid duplicating support to the same enterprises."]
def txt(p): return ''.join(re.findall(r'<w:t[^>]*>([^<]*)',p))
def after_image_before(nexttext, add):
    global x
    ps=re.findall(r'<w:p[ >](?:(?!</w:p>).)*?</w:p>',x,flags=re.S)
    k=[i for i,p in enumerate(ps) if txt(p).startswith(nexttext)][0]
    img=ps[k-1]; assert 'r:embed' in img
    x=x.replace(img, img+''.join(para(t) for t in add),1)
after_image_before('2. Key decisions', N2)
after_image_before('3. Partners and contacts', N3)
after_image_before('Figure 5:', N5)
open(outdir+'/word/document.xml','w').write(x)
