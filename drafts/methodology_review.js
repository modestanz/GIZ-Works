const fs = require("fs");
const { Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell, WidthType, BorderStyle, ShadingType, AlignmentType, Footer, PageNumber, LevelFormat } = require("docx");
const F = "Times New Roman";
const r = (t, o = {}) => new TextRun({ text: t, font: F, size: o.size || 22, bold: o.b, italics: o.i });
const runs = (t, size) => t.split(/(\*\*[^*]+\*\*)/).filter(Boolean).map(s => s.startsWith("**") ? r(s.slice(2, -2), { b: true, size }) : r(s, { size }));
const P = (t, o = {}) => new Paragraph({ alignment: AlignmentType.JUSTIFIED, spacing: { after: o.after ?? 120, line: 264 }, indent: o.indent, children: runs(t) });
const Q = (t) => new Paragraph({ alignment: AlignmentType.JUSTIFIED, spacing: { after: 120, line: 264 }, indent: { left: 400 },
  border: { left: { style: BorderStyle.SINGLE, size: 12, color: "999999", space: 8 } }, children: runs(t) });
const H = (t) => new Paragraph({ spacing: { before: 220, after: 100 }, keepNext: true, children: [r(t, { b: true, size: 24 })] });
const H3 = (t) => new Paragraph({ spacing: { before: 140, after: 60 }, keepNext: true, children: [r(t, { b: true, i: true, size: 22 })] });
const B = (t) => new Paragraph({ numbering: { reference: "b", level: 0 }, spacing: { after: 60, line: 252 }, children: runs(t) });
const bd = { style: BorderStyle.SINGLE, size: 4, color: "999999" };
const C = (t, w, head) => new TableCell({ width: { size: w, type: WidthType.DXA }, borders: { top: bd, bottom: bd, left: bd, right: bd },
  shading: head ? { fill: "E7E6E6", type: ShadingType.CLEAR, color: "auto" } : undefined, margins: { top: 50, bottom: 50, left: 80, right: 80 },
  children: t.split("\n").map(l => new Paragraph({ spacing: { after: 20 }, children: runs(head ? `**${l}**` : l, 17) })) });
const T = (cap, head, rows, w) => [
  new Paragraph({ keepNext: true, spacing: { before: 120, after: 60 }, children: [r(cap, { i: true, size: 20 })] }),
  new Table({ width: { size: w.reduce((a, b) => a + b), type: WidthType.DXA }, columnWidths: w,
    rows: [head, ...rows].map((row, i) => new TableRow({ tableHeader: i === 0, cantSplit: true, children: row.map((c, j) => C(c, w[j], i === 0)) })) }),
  new Paragraph({ spacing: { after: 60 }, children: [] })];
const W4 = [400, 1900, 3600, 3480];

const body = [
  new Paragraph({ spacing: { after: 60 }, children: [r("GIZ R-NBT KAZA | F1-D4 Financial Landscape Analysis", { i: true, size: 20 })] }),
  new Paragraph({ spacing: { after: 60 }, children: [r("Review of “Methodology and Evidence Base” (version 4)", { b: true, size: 32 })] }),
  new Paragraph({ spacing: { after: 200 }, children: [r("MNZ Consult working note, 1 December 2026 | Checked against the V5 report (29 October 2026), the GM3-D10 micro diagnostics (5 November 2026), the Revision Instructions V3 (29 October 2026), the November workshop materials, the source checks of 29 October 2026 and the companion reports", { size: 20 })] }),

  H("1. Overall assessment"),
  P("The methodology is largely current and fit to replace Section 1.5. It answers the reviewer’s main method points: it describes the work as primary plus secondary research, names the interview groups, dates the evidence, explains the rating scales and readiness weights, and states limitations plainly. The six-step approach, the evidence streams (Table B) and the interview record (Table C1) are coherent, and the internal counts check out (20 minuted engagements with 17 organisations or groups; 106 survey responses that add up by country; 92 references in the V5 list, consistent with “around 90”)."),
  P("Before it is finalised, though, three kinds of issue need attention: **(1) a few internal inaccuracies** (Section 2); **(2) places where the methodology describes something the report does not yet do or states differently** (Section 3), where either the report or the methodology must change; and **(3) gaps against the Revision Instructions V3 and later notes** (Section 4). Paste-ready text is in Section 5."),
  P("**Limit of this check.** It was made against the V5 report on file. If a later version (for example after the KAZA Secretariat comments) has already changed the points in Section 3, those items can be closed. The F5-D8 finance segment reports and interview minutes were not available to this check, so their content is taken as stated."),

  H("2. Corrections within the methodology"),
  ...T("Table 1: Internal inaccuracies", ["#", "Where", "Issue", "Suggested fix"], [
    ["1", "Table D, Botswana and Zimbabwe interview counts", "The note says multi-country sessions are counted under each Partner State represented, but NASRIA/BOSRIA (listed for Namibia and Botswana in Table C1) is not counted for Botswana, and the SADC-DFRC session (which SMEDCO attended) is not counted for Zimbabwe.", "Botswana: 7 (add NASRIA/BOSRIA). Zimbabwe: 7 (add SADC-DFRC). Check the Macro Diagnostic column the same way."],
    ["2", "Table D, Zambia roundtables", "The Victoria Falls mini roundtable covered the Hwange–Victoria Falls–Livingstone corridor and included Zambian participants (for example ZATO, the Livingstone Lodges and Guesthouses Association, Clamuso Travel and Nawali Investments on the register).", "Zambia roundtables: “Maun RT (Sep); Victoria Falls mini RT (Nov)”."],
    ["3", "Section 7, interview gaps", "“No commercial bank was interviewed in Angola, Namibia or Zimbabwe” implies Botswana had one. None is listed: CEDA and NDB are DFIs, Agora is a microfinance institution, GreenLoop a verifier.", "“Only one commercial bank (FNB Zambia) was interviewed; Partner State views of commercial banks rely on published material, the Roundtable and DFI and guarantee-scheme interviews.”"],
    ["4", "Section 5, “Who assigned the ratings”", "Refers to “Table 3 and Table 56”. In V5, Table 56 explains the score points and Table 57 holds the criteria, weights and scores.", "“Tables 3, 56 and 57” (check against the final numbering)."],
    ["5", "Section 5, currency conversions", "Says conversions use central bank rates of 24 November 2026 for the MSME definitions table; the V5 table note says exchange rates of 10–11 September 2026 (from the Macro Diagnostic).", "Recalculate the table at 24 November and update its note, or change the methodology to 10–11 September."],
    ["6", "Table C3 and Table B, mini roundtable participants", "“About 24–27” (Victoria Falls) and “about 20” (Maun) are estimates. The pre-event registers listed 13 local organisations plus a team of 5 at each venue.", "Report signed attendance by venue (with women and men if recorded), and state that the counts come from the signed registers."],
    ["7", "Section 3.6, note under Table C6", "Says the Univisa source is not yet in the reference list. V5 already cites Business Standard (2024) on the 2024 Livingstone summit and the planned extension.", "Cite Business Standard (2024) and delete the note."],
    ["8", "Table C6", "The World Bank press release of 7 May 2026 on the USD 10 million GEF grant to capitalise the CORB Fund is cited in V5 (Section 2.6) but missing from the KAZA-specific list.", "Add: World Bank (2026) press release, 7 May (Section 2.6)."],
  ], W4),

  H("3. Methodology and report do not yet match"),
  P("Each item below is either a claim in the methodology that the report does not yet support, or new interview evidence that the report has not yet absorbed. Fix the report, or soften the methodology."),
  ...T("Table 2: Consistency between methodology and report", ["#", "Topic", "What the methodology says vs the report", "Suggested fix"], [
    ["9", "Sensitivity check", "Section 5 says a sensitivity check in Section 9.2 shows how bands change if scores move by one point. V5 Section 9.2 has no sensitivity check.", "Add the check to 9.2 (text in Section 5.3 below) or delete the sentence."],
    ["10", "Survey base", "Methodology: 106 responses (6 October export). Micro diagnostics: 141 (5 November export). V5 still quotes the September draft (71 respondents: “33 of 71”, “29 of 71”, “15 of 19 in Zimbabwe and 18 of 24 in Botswana”).", "Update the V5 figures in 1.5 and Chapter 8 to the 106-response base (Macro Diagnostic V2) and state in the methodology that the GM3-D10 micro diagnostics use the later 141-response export."],
    ["11", "Botswana guarantee and readiness score", "Table C1 records BOSRIA’s expansion into Botswana and CEDA’s insurance-backed cover of 60–80% of collateral shortfalls; the Maun micro diagnostic records a regional guarantee subsidiary launched in Botswana in March 2026 with 60% cover. V5 still says Botswana has no operational guarantee scheme and scores criterion 1 at 1.", "Update the Botswana chapter, Table 55 and the readiness score. If criterion 1 rises to 2, Botswana scores 3.55; at 3 it reaches 3.75, the threshold for “ready to pilot now”. Show this in the sensitivity check."],
    ["12", "CORB Fund status", "Table C1 (OKACOM, 14 August): registered in 2019 as a company limited by guarantee and operational. V5 Section 2.6: “legal registration status to be confirmed”.", "Update V5 Section 2.6 with the interview finding, citing the interview and the May 2026 World Bank grant."],
    ["13", "ECGC partners", "Table C1: about 13 banks and 34 MFIs (follow-up call; also in GM3-D10). V5 Section 9.1: 13 banks and 21 MFIs “by 2021”.", "Use the current figure with its date and source; keep 2021 only as history."],
    ["14", "Source tags and confidence grades", "Tables E and F say tables carry source tags and key findings carry confidence grades. V5 applies neither.", "Apply tags in the product, institution and synthesis tables and grade the key findings in Chapter 9, or say that tags and grades are recorded in the evidence matrix rather than in the report."],
    ["15", "Basis of each rating", "Section 5 says “each rating table states the basis of the rating”. V5 has a basis column only in the product-terms tables; the partner-institution tables have none.", "Add a “Basis” column (published / interview / institution-confirmed) to the five partner-institution tables, or narrow the claim."],
    ["16", "Interview evidence not yet in the country chapters", "Several C1 findings sharpen the product-terms tables: SMEDCO prices at 2–5% a month over 3–24 months, against MFIs at up to 15% a month and banks at about 35% a year; FNB Zambia offers 3–4-month seasonal repayment holidays and scored credit; DBN lends only to registered businesses; the TUI Care Foundation’s only stated RTFF entry requirement is formal registration.", "Feed these into the Zimbabwe, Zambia and Namibia terms tables (tagged [KII]) and into Section 10.3, since the registration requirement confirms why a formalisation pathway is needed."],
  ], W4),

  H("4. Gaps against the Revision Instructions V3 and later notes"),
  ...T("Table 3: Points to add", ["#", "Requirement", "Status in the methodology", "Suggested addition"], [
    ["17", "MSME voice: 3–4 individual interviews per country, recording owner’s sex and age (Instructions, section 6)", "Not mentioned. The mini roundtables gave group input from enterprises, which is not the same as individual interviews.", "Report the interviews as an evidence stream (number by country, sample source, sex and age), or state plainly that they were not completed, why, and when they will be. See text in Section 5.4."],
    ["18", "Anonymous finance cards (designed for the mini roundtables)", "Section 3.3 says table sheets and questionnaires were not part of the finance segment reports, but does not mention the cards.", "State whether cards were collected and analysed (number, value chains, sex and age). If they were, add them as an evidence stream tagged [RT]; if not, list it as a limitation."],
    ["19", "Data-gaps passage (Instructions, section 4)", "Partly covered: councils hold informal-sector data. Missing: the LEA informal-sector database (reported but not accessible); the recommendation to digitise council registrations; acknowledgement of the city council input; the status of the North West District Council interview.", "Add the paragraph in Section 5.5."],
    ["20", "Physical and digital access (roads, branches, agents, network, USSD)", "Not described as part of the method.", "Add to Step 4: “… and the physical and digital infrastructure that supports finance for communities next to protected areas (Section 8.5)”. Add a limitation: no corridor-level mapping of branches, agents or network coverage was found; that table is qualitative."],
    ["21", "Product analysis (definitions, pricing, tenor, ticket size, collateral, basis)", "Step 2 mentions only access and relevance ratings.", "Extend Step 2: “… and record indicative pricing, tenor, ticket size and collateral norms for each product, anchored to each central bank’s policy rate at a stated date (September 2026)”."],
    ["22", "Verification of headline statistics", "Section 6 says figures were traced to original sources where possible, but does not record the outcome. The informality check of 29 October confirmed ZIMSTAT (76.1% of establishments informal) and ZamStats (95.6% of MSMEs informal), replaced Angola’s 60% (a quote) with INE’s figure of about 80% of employment, and could not confirm Botswana’s 84% or the Zambezi 74%.", "Add a QA bullet (Section 5.6) and grade the unconfirmed figures “desk-only”, or remove them."],
    ["23", "Regulatory sources checked", "Table C4 covers Angola’s law well but omits laws whose dates were verified and that V5 cites.", "Add: Botswana Banking Act 2023 (in force 15 August 2025); Namibia FIMA and NAMFISA Act (in force 1 May 2026); Zambia Banking and Financial Services Act No. 9 of 2026."],
    ["24", "Stakeholder database annex", "Not mentioned.", "Add a sentence: Annex A lists all stakeholders named in the report; its “interviewed” column is completed from Tables C1 and C3. Reconcile it with the 69-institution contact database in the companion Barriers and Opportunities Report, so there is one list."],
    ["25", "Companion reports", "The Financial Barriers and Opportunities Report and the MSME Investment Readiness Assessment draw on the same interviews and survey.", "State that the three reports share one evidence base, and keep figures (survey base, guarantee terms, readiness) consistent across them."],
    ["26", "Gender and age", "Covered only as a limitation.", "Add how they were collected: owner’s sex and year of birth on finance cards and in interviews, with consent; age recorded as year of birth because youth bands differ between Partner States; national survey figures used where tourism-specific data are absent."],
  ], W4),

  H("5. Paste-ready text"),
  H3("5.1 Table D rows (replace)"),
  ...T("Revised rows", ["Partner State", "F1-D4 minuted interviews", "Roundtables"], [
    ["Botswana", "7 (CEDA, Agora, GreenLoop, NDB/LEA, NASRIA/BOSRIA, ITC ×2)", "Maun RT (Sep); Maun mini RT (Nov)"],
    ["Zambia", "3 (FNB ×2, MSMED)", "Maun RT (Sep); Victoria Falls mini RT (Nov)"],
    ["Zimbabwe", "7 (SMEDCO ×2, ECGC ×2, Women’s Bank, All Women Connect, SADC-DFRC)", "Maun RT (Sep); Victoria Falls mini RT (Nov)"],
  ], [1800, 4800, 2780]),
  H3("5.2 Limitation on the interview record (replace the fourth bullet in Section 7)"),
  Q("**Gaps in the interview record.** Angola’s interview evidence comes from one interpreted conversation and BDA’s participation in the SADC-DFRC session; banks approached in Angola did not respond in time. Only one commercial bank (FNB Zambia) was interviewed, so commercial banks’ views in the other four Partner States rest on published material, the Roundtable and interviews with DFIs and guarantee schemes. Zambia’s evidence rests on one bank and the Ministry."),
  H3("5.3 Sensitivity check (for Section 9.2 of the report)"),
  Q("Because the scores are judgements, the bands were tested by moving each criterion score by one point. A one-point change alters a country’s weighted score by 0.10–0.20. Angola (1.35) and Namibia (3.15) stay in the same band under any single change, and Zambia (4.10) stays “ready to pilot now”. Zimbabwe (3.90) is close to the threshold: a one-point reduction on any of the three 20% criteria would move it to “ready with adjustments” (3.70). Botswana (3.35) would move up only if its guarantee score rose by two points, to 3.75. The ranking should therefore be read as two groups, Zambia and Zimbabwe ahead of Botswana and Namibia, rather than as a strict order."),
  P("If item 11 is resolved by rescoring Botswana’s criterion 1, update the Botswana figures in this paragraph.", { after: 120 }),
  H3("5.4 MSME interviews (new paragraph in Section 3; choose the version that applies)"),
  Q("**If completed:** To add the voice of enterprises, [n] individual MSME interviews of about 30 minutes were held in [countries] between [dates], sampled from enterprises the programme already works with and including [n] informal or community enterprises. Interviews covered funding history, demand for finance and barriers; owner’s sex and year of birth were recorded with consent ([n] women, [n] men; [n] aged 35 or under). Findings are tagged [KII-MSME] and reported in Chapter 8."),
  Q("**If not completed:** Individual MSME interviews (3–4 per country) were planned to add the voice of enterprises but had not been completed by [date] because [reason]. Enterprise views in this report therefore come from the Macro Diagnostic survey and the mini roundtable finance segments, which are group settings. The interviews are scheduled for [date] and will be reported in [deliverable]."),
  H3("5.5 Data gaps on informal enterprises (add to Section 7, first bullet)"),
  Q("Nobody can currently say how many informal tourism businesses operate in the KAZA components. Data on informal enterprises sit mostly with municipalities and councils, in records such as hawkers’ licences and trader permits, which are largely paper-based and have not been included in digitisation or capacity-building programmes. An informal-sector database is reported to be held by LEA in Botswana but was not accessible for this study, and its contents are not reported. The input of a city council participant at the roundtable confirmed the central role of councils [name the council]. [The planned interview with the North West District Council (Maun) was held on [date] / has not yet been held.] Ministries responsible for local government should consider digitising council registrations, as has been done for company registrars."),
  H3("5.6 Verification of headline statistics (add to Section 6)"),
  Q("Headline informality figures were checked against primary statistics in October 2026. The ZIMSTAT Economic Census 2024–25 (76.1% of establishments informal) and the ZamStats 2022 MSME Finance Survey (95.6% of MSMEs in the informal sector) were confirmed. Angola’s figure was replaced with INE’s employment survey (about four in five employed people work informally), because the earlier 60% was an association statement. Botswana’s 84% (FinScope MSME 2024) and the 74% for the Zambezi region (Namibia Labour Force Survey 2018, via the Bank of Namibia diagnostic) could not be confirmed from the primary documents and are graded desk-only [or: have been replaced]."),

  H("6. Suggested order of work"),
  B("**Before resubmission:** items 1–8 (methodology only), then 9–13 (report and methodology together), because the Botswana guarantee and the survey base affect the readiness ranking and Chapter 8."),
  B("**Then:** items 14–16 (tags, basis column, interview evidence in the terms tables) and 17–26 (additions)."),
  B("**Confirm with the team:** whether the MSME interviews and the North West District Council interview took place; whether finance cards were collected at both venues; the dates marked [confirm] in Table C1; and the signed attendance at each mini roundtable."),
];

const doc = new Document({
  styles: { default: { document: { run: { font: F, size: 22 } } } },
  numbering: { config: [{ reference: "b", levels: [{ level: 0, format: LevelFormat.BULLET, text: "•", alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 360, hanging: 260 } } } }] }] },
  sections: [{ properties: { page: { size: { width: 11906, height: 16838 }, margin: { top: 1200, right: 1260, bottom: 1200, left: 1260 } } },
    footers: { default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.CENTER, children: [new TextRun({ children: ["Page ", PageNumber.CURRENT, " of ", PageNumber.TOTAL_PAGES], font: F, size: 18 })] })] }) },
    children: body }],
});
Packer.toBuffer(doc).then(b => { fs.writeFileSync("F1-D4_Methodology_Review_Notes_01DEC2026.docx", b); console.log("ok"); });
