const fs = require("fs");
const { Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell, WidthType, BorderStyle, ShadingType, AlignmentType, Footer, PageNumber, LevelFormat } = require("docx");
const F = "Times New Roman";
const r = (t, o = {}) => new TextRun({ text: t, font: F, size: o.size || 24, bold: o.b, italics: o.i, highlight: o.hl, color: "000000" });
const runs = (t, size) => t.split(/(\*\*[^*]+\*\*|\[confirm[^\]]*\])/).filter(Boolean).map(s =>
  s.startsWith("**") ? r(s.slice(2, -2), { b: true, size }) : s.startsWith("[confirm") ? r(s, { size, hl: "yellow" }) : r(s, { size }));
const P = (t) => new Paragraph({ alignment: AlignmentType.JUSTIFIED, spacing: { after: 140, line: 276 }, children: runs(t) });
const H1 = (t) => new Paragraph({ spacing: { after: 160 }, children: [r(t, { b: true, size: 28 })] });
const H2 = (t) => new Paragraph({ spacing: { before: 240, after: 120 }, keepNext: true, children: [r(t, { b: true })] });
const LEAD = (t) => new Paragraph({ alignment: AlignmentType.JUSTIFIED, spacing: { after: 160 }, children: [r("In brief: ", { b: true, i: true }), r(t, { i: true })] });
const B = (t) => new Paragraph({ numbering: { reference: "b", level: 0 }, alignment: AlignmentType.JUSTIFIED, spacing: { after: 80 }, children: runs(t) });
const NOTE = (t) => new Paragraph({ spacing: { after: 140 }, children: runs(t, 20).map(x => x) });
const bd = { style: BorderStyle.SINGLE, size: 4, color: "000000" };
const C = (t, w, head) => new TableCell({ width: { size: w, type: WidthType.DXA }, borders: { top: bd, bottom: bd, left: bd, right: bd },
  margins: { top: 40, bottom: 40, left: 90, right: 90 },
  children: t.split("\n").map(l => new Paragraph({ spacing: { after: 20 }, children: runs(head ? `**${l}**` : l, 18) })) });
const T = (cap, head, rows, w) => [
  new Paragraph({ keepNext: true, spacing: { before: 160, after: 80 }, children: [r("Table 10.x: ", { b: true, size: 20 }), r(cap, { i: true, size: 20 })] }),
  new Table({ width: { size: w.reduce((a, b) => a + b), type: WidthType.DXA }, columnWidths: w,
    rows: [head, ...rows].map((row, i) => new TableRow({ tableHeader: i === 0, cantSplit: true, children: row.map((c, j) => C(c, w[j], i === 0)) })) }),
  new Paragraph({ spacing: { after: 80 }, children: [] })];

const body = [
  new Paragraph({ spacing: { after: 200 }, children: [r("Draft for discussion: proposed restructure of Chapter 10 of the F1-D4 Financial Landscape Analysis, positioning the RTFF. Numbering follows V5; table numbers are placeholders (10.x) and will be renumbered when inserted. Yellow text is to be confirmed.", { i: true, size: 20 })] }),
  H1("10. The RTFF and National Financing Mechanisms"),
  LEAD("the KAZA Regenerative Tourism Finance Facility (RTFF) is the programme’s pilot instrument, and this analysis was designed to inform where and on what terms it can reach R-NBT MSMEs. The evidence suggests it fits registered, trading enterprises with a buyer, around Victoria Falls–Livingstone first. It cannot on its own reach micro and informal enterprises, finance vehicles and equipment over three to five years, or remove currency risk. National guarantee schemes, development lenders, grant programmes and community funds should therefore be built around it: to de-risk it, to prepare enterprises for it, to finance what it cannot, and to carry delivery after handover."),

  H2("10.1 The RTFF: What It Is and What the Evidence Shows"),
  P("The RTFF was presented by the TUI Care Foundation, with EU–German Cooperation, at the Finance Implementation Lab of the Regional Roundtable in Maun on 23 September 2026. The TUI Care Foundation would administer the facility and decide on loans during the pilot; GIZ produces the pipeline and sets eligibility, preference and exclusion criteria with its advisers; and delivery is to be handed over to the KAZA Secretariat afterwards. Its parameters apply only once confirmed in approved terms. Table 10.x sets the design as presented against what this analysis found."),
  ...T("The RTFF as presented and what the evidence shows", ["Feature", "As presented (September 2026)", "What this analysis found", "Implication"], [
    ["Ticket size", "Tier 1 EUR 1,000–10,000; Tier 2 EUR 10,000–30,000; 82.5% of capital in Tier 2", "62% of Okavango–Maun respondents turn over less than BWP 200,000; many micro enterprises need less than Tier 1", "Raise the Tier 1 share, or pair the RTFF with smaller routes (Section 10.3)"],
    ["Eligibility", "Formally registered businesses (TUI’s only stated entry requirement)", "Most micro enterprises are informal; Maun craft and women’s groups are blocked by registration, accounts and records", "A formalisation pathway and group routes are needed before the RTFF (Section 10.5)"],
    ["Security", "No collateral; linked to a credible buyer demand record", "Collateral is the main barrier in Victoria Falls (10 of 19); 60% of Victoria Falls trade suppliers and most Maun craft suppliers sell without written contracts", "The buyer link needs written orders or supply agreements to attach to"],
    ["Price", "About 8–10%, stepping down for regenerative and social milestones", "Bank loans at about 28% in Victoria Falls; asks of 0–10%; in Maun access matters more than cost", "The price is competitive; milestones must be simple to verify"],
    ["Term and repayment", "Up to 24 months (18–24 months for the pilot)", "Victoria Falls asks mostly three to five years, for vehicles and equipment; both sites want seasonal repayment and a grace period", "Build in seasonality; longer asset loans need a national lender alongside"],
    ["Currency", "EUR", "Income is in USD, ZiG, kwacha or pula; foreign loans in Zimbabwe must be registered under exchange control", "Resolve currency risk and the legal route country by country before disbursement"],
    ["Support", "16 hours of mentoring; capital released after coaching milestones", "Coaching ranked first at both mini roundtables; finance ranked last; financial literacy the top coaching need", "Keep coaching before credit, as designed"],
    ["Scale", "First cohort of about 50 enterprises from about 150 referrals", "Pipeline is deepest in Victoria Falls–Livingstone; thin in Hwange, community areas and Angola", "Start where the pipeline is; build others through readiness support"],
    ["Inclusion", "At least 60% of finance to women- or youth-led enterprises", "Women own 36% (corridor) and 48% (Maun) of survey enterprises; youth ownership is thin; age bands differ", "Agree one definition; count by owner’s sex and year of birth"],
  ], [1300, 2300, 3000, 2426]),
  NOTE("Sources: TUI Care Foundation (2026); GM3-D10 micro diagnostics (November 2026); Nyirenda (2026f); interviews in Table C1 of the methodology. [confirm parameters against the approved terms]"),

  H2("10.2 Where the RTFF Fits, and Where It Does Not"),
  P("The RTFF fits a specific part of the MSME population: registered enterprises already trading with a lodge, hotel or operator, which need working capital or modest equipment to fill orders. Table 10.x shows how the other parts of the population would be served, so that the RTFF is neither stretched to cases it was not designed for nor left without a pipeline."),
  ...T("The finance ladder: who the RTFF serves and who is served alongside it", ["Enterprise type", "Typical need", "RTFF role", "Main route alongside or instead"], [
    ["Informal producers and community groups (foundational)", "Materials, small equipment, cash to bridge late payment", "None until registered", "Savings groups, community revolving funds, readiness grants, CORB Fund in the basin states"],
    ["Small registered suppliers (emerging)", "Working capital under or near Tier 1", "Tier 1 after coaching", "Microfinance, Chema Chema, CEEC Busulu, SMEDCO, ZWMB group lending"],
    ["Regular lodge suppliers (trading and growing)", "Order-linked working capital; modest equipment", "Core: Tier 1 or Tier 2 against a buyer order", "Guarantee-backed bank loans; supplier finance with anchor operators"],
    ["Established operators (market-ready)", "Vehicles, boats, premises over three to five years", "Limited by term and ticket size", "Banks with guarantees (CGS, ZCGS, ECGC, BOSRIA); DBN, CEDA, NDB; asset finance"],
  ], [2200, 2300, 1900, 2626]),

  H2("10.3 National Mechanisms Around the RTFF"),
  P("The five mechanisms identified in this analysis are not alternatives to the RTFF. Each has a defined role relative to it."),
  ...T("Candidate national mechanisms and their role relative to the RTFF", ["Mechanism", "Role relative to the RTFF", "Lead partners (indicative)", "Where"], [
    ["1. Contract-backed supplier finance", "The RTFF’s own buyer link: written orders or supply agreements that a loan can attach to; buyer-deducted repayment", "Anchor operators and DMCs; Stanbic (Wilderness model); associations", "All; strongest in Botswana and Victoria Falls–Livingstone"],
    ["2. Tourism windows in national guarantee schemes", "De-risking: guarantees on partner-bank loans that exceed RTFF tickets or terms; possible risk-sharing on RTFF portfolios", "CGS/NASRIA, BOSRIA and CEDA insurance cover, ZCGS, ECGC, FGC; AGF", "All five"],
    ["3. Community revolving funds", "Feeder and complement: finance for groups the RTFF cannot reach; a savings record that leads to RTFF eligibility", "Conservancies, community trusts, CRBs, RDCs, CCFN; CORB Fund", "Namibia, Botswana, Zambia, Zimbabwe"],
    ["4. Green asset finance and leasing", "Complement: longer-tenor finance for solar, water, vehicles and boats", "EIF, DBN, IDBZ; bank asset finance; WWF-supported green credit lines", "All"],
    ["5. Readiness and grant-to-loan facility", "Feeder: coaching, registration support and small grants that prepare enterprises for the RTFF", "GIZ, ITC Green Value Chain grants, LEA, INAPEM, EU; MSME LOOP", "All; priority in Angola and community areas"],
  ], [2000, 3100, 2400, 1526]),

  H2("10.4 Where to Start"),
  P("The readiness ranking (Section 9.2) points to Victoria Falls–Livingstone for the first cohort: Zambia and Zimbabwe are ready to pilot, with an active guarantee scheme, lenders a short distance away and a deep tourism market. Two conditions apply: the exchange-control and legal route must be confirmed in both countries, and a written-order requirement must be workable for suppliers who now sell informally."),
  B("**Botswana:** Route A (an RTFF phase, if selected and a legal route is confirmed) or Route B (coaching and market access with referral to CEDA, NDB, BOSRIA-backed bank loans and ITC grants). The Wilderness–Stanbic supplier model can serve as the buyer link in either route."),
  B("**Namibia:** national instruments are strong but rarely reach the Zambezi and Kavango regions. Use the RTFF only where a buyer pipeline exists; otherwise CGS and DBN with conservancy-based funds."),
  B("**Angola:** readiness first. Grants, coaching and FGC-backed microcredit before any RTFF lending."),

  H2("10.5 Design Principles"),
  B("Coaching and financial literacy before credit, with capital released on milestones."),
  B("Two products rather than one: order-linked working capital (RTFF core) and a longer asset loan through national lenders."),
  B("Repayment that follows the season, with a grace period and repayment deducted by the buyer where a contract allows."),
  B("Simple, verifiable regenerative and social milestones for the step-down."),
  B("Group routes, paper and local-language applications, and mobile-money repayment for enterprises outside the hub towns."),
  B("Payment terms tackled alongside the loan: deposits on orders and written contracts, especially for craft producers on 30–90 day or consignment terms."),
  B("One indicator set and one definition of women- and youth-led, recorded by owner’s sex and year of birth."),

  H2("10.6 Facilitating a Formalisation Pathway"),
  P("[Retain V5 Section 10.3 here.] Because the RTFF lends only to registered businesses, the formalisation pathway is the bridge between Mechanisms 3 and 5 and the RTFF: from group recognition, to a council licence, to registration when a specific order or loan makes it worthwhile."),

  H2("10.7 After the Pilot: Handover"),
  P("Delivery is to pass from the TUI Care Foundation to the KAZA Secretariat after the pilot. Whether the fund revolves or is depleted is still open. Interviews point to three options for a long-term home, which are not mutually exclusive: national development lenders and guarantee schemes as channels (ECGC, SMEDCO and DBN indicated interest, and ECGC questioned direct fund control by the TUI Care Foundation); wholesale green credit lines through banks; and the KAZA Conservation Trust Fund now being prepared under GEF ID 12248. The choice should be recorded before the pilot starts, so that pilot data, governance and reporting are set up for it. [confirm current position of the TUI Care Foundation and KAZA Secretariat]"),

  H2("10.8 Next Steps"),
  P("[Retain V5 Section 10.4, adding:] confirm the RTFF’s approved terms (tier shares, term, currency, step-down milestones); complete the country legal and exchange-control check for the first cohort; agree with anchor operators the written-order format the buyer link will use; and agree with partner guarantee schemes and lenders how they will take enterprises above RTFF limits."),
];

const doc = new Document({
  styles: { default: { document: { run: { font: F, size: 24 } } } },
  numbering: { config: [{ reference: "b", levels: [{ level: 0, format: LevelFormat.BULLET, text: "•", alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 360, hanging: 260 } } } }] }] },
  sections: [{ properties: { page: { size: { width: 11906, height: 16838 }, margin: { top: 1440, right: 1440, bottom: 1440, left: 1440 } } },
    footers: { default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.CENTER, children: [new TextRun({ children: ["Page ", PageNumber.CURRENT, " of ", PageNumber.TOTAL_PAGES], font: F, size: 18 })] })] }) },
    children: body }],
});
Packer.toBuffer(doc).then(b => { fs.writeFileSync("F1-D4_Chapter10_RTFF_Draft.docx", b); console.log("ok"); });
