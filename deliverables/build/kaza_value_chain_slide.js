// KAZA Tourism Value Chain — Financing Opportunities: one editable 16:9 slide rebuilt from the HTML version
const pptxgen = require("pptxgenjs");
const JSZip = require(require.resolve("jszip", { paths: [require("path").dirname(require.resolve("pptxgenjs"))] }));
const fs = require("fs");

const out = process.argv[2];
const pres = new pptxgen();
pres.layout = "LAYOUT_WIDE"; // 13.333 x 7.5
pres.title = "KAZA Tourism Value Chain — Financing Opportunities";
pres.theme = { headFontFace: "Calibri", bodyFontFace: "Calibri" };

const C = {
  page: "F9F9F7", card: "FCFCFB", text: "0B0B0B", sec: "52514E", muted: "898781", grid: "E1E0D9", base: "C3C2B7", ring: "E2E2E2",
  s: ["2A78D6", "EB6834", "1BAF7A", "EDA100", "E87BA4", "008300"],
  b: ["4A3AA7", "E34948", "52514E"],
};
const FONT = "Calibri";
const s = pres.addSlide();
s.background = { color: C.page };
const T = (text, o) => s.addText(text, { isTextBox: true, margin: 0, fontFace: FONT, color: C.text, valign: "top", ...o });

// header
T("KAZA Tourism Value Chain — Financing Opportunities", { x: 0.4, y: 0.2, w: 12.5, h: 0.42, fontSize: 20, bold: true });
T("Six stages of the nature-based tourism value chain across the Kavango-Zambezi (KAZA) region, mapped against the financing mechanisms identified through the RNBT financial landscape analysis — from land access through to reinvestment.",
  { x: 0.4, y: 0.6, w: 10.5, h: 0.36, fontSize: 10, color: C.sec });
T("Angola · Botswana · Namibia · Zambia · Zimbabwe", { x: 0.4, y: 0.97, w: 6, h: 0.18, fontSize: 8.5, color: C.muted });
const label = (t, y) => T(t.toUpperCase(), { x: 0.4, y, w: 8, h: 0.2, fontSize: 8, bold: true, color: C.muted, charSpacing: 1 });
label("Value chain stages & stage-level financing", 1.22);

const stages = [
  ["Land & Resource Access", "Concessions, CBNRM land rights, conservancy and community-trust agreements underpinning enterprise siting.",
    [["CBNRM revenue-sharing", "CAMPFIRE · conservancies · community trusts"], ["Wildlife Credits digital PES", "Namibia"], ["Game Products Trust Fund grants", "Namibia"], ["KAZA Conservation Trust Fund", "in development"], ["R-NBT grant facilities", "EU / German co-financing"]]],
  ["Enterprise Establishment & Inputs", "Infrastructure, equipment, working capital and skills needed to set up or grow a tourism MSME.",
    [["SACCOs / cooperative credit"], ["VSLAs, chilimba, mukando", "informal revolving funds"], ["EIB-backed bank credit lines", "Stanbic, First Capital, ZICB"], ["MSME credit guarantee schemes", "e.g. ECGC-type collateral substitute"], ["R-NBT financial mechanism testing", "adapted funding instruments"]]],
  ["Core Service Delivery", "Accommodation, guiding, transport/mobility and activity operations — the visitor-facing core.",
    [["Guarantee-backed commercial bank loans"], ["Asset & business-interruption insurance"], ["Parametric / human-wildlife conflict insurance", "emerging"], ["Digital finance & mobile money"]]],
  ["Ancillary & Community Enterprises", "Crafts, food & beverage supply, curios and cultural experiences that extend value into the community.",
    [["Informal revolving funds", "VSLA / chilimba / mukando"], ["SACCOs"], ["R-NBT skills development", "via Business Support Organisations"], ["Proposed Conservation-Tourism Bridge Facility", "concept"]]],
  ["Marketing, Distribution & Market Access", "Branding, booking channels and linkages connecting KAZA operators to source markets.",
    [["R-NBT market integration pillar", "links to EU tour operators"], ["ATCMA SADC trade competitiveness programme", "EU / UNIDO / ITC"], ["Digital platforms & OTAs"]]],
];

// a bulleted list; bullets are recoloured after writing (pptxgenjs cannot colour bullets)
const listRuns = (items) => {
  const runs = [];
  items.forEach(([a, tag], i) => {
    const last = i === items.length - 1;
    runs.push({ text: a, options: { fontSize: 8.5, bullet: { code: "25CF", indent: 9 }, paraSpaceAfter: 2.5, breakLine: !tag && !last } });
    if (tag) runs.push({ text: tag, options: { fontSize: 6.5, color: C.muted, softBreakBefore: true, breakLine: !last } });
  });
  return runs;
};
const card = (x, y, w, h, col, n) => {
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h, rectRadius: 0.08, fill: { color: C.card }, line: { color: C.ring, width: 0.75 }, objectName: `Stage ${n} card` });
  s.addShape(pres.shapes.RECTANGLE, { x: x + 0.06, y, w: w - 0.12, h: 0.05, fill: { color: col }, line: { color: col, width: 0 }, objectName: `Stage ${n} bar` });
  s.addShape(pres.shapes.OVAL, { x: x + 0.14, y: y + 0.17, w: 0.24, h: 0.24, fill: { color: col }, line: { color: col, width: 0 } });
  T(String(n), { x: x + 0.14, y: y + 0.17, w: 0.24, h: 0.24, fontSize: 9, bold: true, color: "FFFFFF", align: "center", valign: "middle" });
};

const X0 = 0.4, GAP = 0.26, CW = (12.53 - 4 * GAP) / 5, CY = 1.42, CH = 2.95;
stages.forEach(([name, desc, items], i) => {
  const x = X0 + i * (CW + GAP), col = C.s[i];
  card(x, CY, CW, CH, col, i + 1);
  T(name, { x: x + 0.14, y: CY + 0.46, w: CW - 0.28, h: 0.34, fontSize: 10, bold: true });
  T(desc, { x: x + 0.14, y: CY + 0.82, w: CW - 0.28, h: 0.42, fontSize: 7.5, color: C.sec });
  T("FINANCING OPPORTUNITIES", { x: x + 0.14, y: CY + 1.28, w: CW - 0.28, h: 0.16, fontSize: 7, bold: true, color: C.muted, charSpacing: 0.5 });
  T(listRuns(items), { x: x + 0.12, y: CY + 1.46, w: CW - 0.22, h: CH - 1.52, objectName: `list-${col}` });
  if (i < 4) T("→", { x: x + CW, y: CY + CH / 2 - 0.15, w: GAP, h: 0.3, fontSize: 12, color: C.base, align: "center", valign: "middle" });
});

// loop note and stage 6
T([{ text: "↓  ", options: { color: C.base, fontSize: 10 } }, { text: "value and revenue loop back to the start of the chain", options: { fontSize: 8, color: C.muted } }],
  { x: 0.45, y: CY + CH + 0.03, w: 6, h: 0.2, valign: "middle" });
const Y6 = CY + CH + 0.27, H6 = 0.8, col6 = C.s[5];
card(X0, Y6, 12.53, H6, col6, 6);
T("Reinvestment & Value Retention", { x: X0 + 0.5, y: Y6 + 0.17, w: 4, h: 0.24, fontSize: 10.5, bold: true, valign: "middle" });
T("Profit and conservation-revenue reinvestment back into enterprises, communities and resource stewardship — where it re-enters the chain at Stage 1.",
  { x: X0 + 0.14, y: Y6 + 0.45, w: 4.3, h: 0.32, fontSize: 7.5, color: C.sec });
T("FINANCING OPPORTUNITIES", { x: X0 + 4.75, y: Y6 + 0.16, w: 3, h: 0.16, fontSize: 7, bold: true, color: C.muted, charSpacing: 0.5 });
[["CBNRM benefit distribution", "currently one-off spending, not revolving"], ["Community trusts & GPTF grants"], ["Proposed revolving conservation-tourism finance model", "the identified gap"]]
  .forEach((it, i) => T(listRuns([it]), { x: X0 + 4.73 + i * 2.6, y: Y6 + 0.36, w: 2.5, h: 0.4, objectName: `list-${col6}` }));

// cross-cutting bands
const YB = Y6 + H6 + 0.1;
label("Cross-cutting layers spanning the whole chain", YB);
const bands = [
  ["Conservation & Water Governance Layer", "De-risks and enables enterprises across every stage of the chain",
    [["OKACOM", " — basin water security & Decision Support System"], ["KAZA CBNRM structures", " — CAMPFIRE, conservancies, GMAs"], ["EU NaturAfrica"], ["SWM Programme"], ["CBT Programme"]]],
  ["Risk Mitigation Layer", "Makes lending and investment at every stage viable for financiers",
    [["Insurance houses", " — e.g. ECGC-type credit guarantee & asset cover"], ["EFSD+ guarantees", " — backing EIB on-lending"], ["MSME credit guarantee schemes", " — collateral substitution"]]],
  ["Regional Institutional & Coordination Layer", "Sets the strategy and mobilises finance across the region",
    [["KAZA Secretariat"], ["R-NBT", " — GIZ · Expertise France · AICS"], ["OKACOM"], ["Peace Parks Foundation"]]],
];
const BH = 0.38, BG = 0.06;
bands.forEach(([title, sub, pills], i) => {
  const y = YB + 0.22 + i * (BH + BG), col = C.b[i];
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: X0, y, w: 12.53, h: BH, rectRadius: 0.06, fill: { color: C.card }, line: { color: C.ring, width: 0.75 } });
  s.addShape(pres.shapes.RECTANGLE, { x: X0, y: y + 0.01, w: 0.06, h: BH - 0.02, fill: { color: col }, line: { color: col, width: 0 } });
  T([{ text: title, options: { bold: true, fontSize: 9, breakLine: true } }, { text: sub, options: { fontSize: 7, color: C.muted } }],
    { x: X0 + 0.18, y: y + 0.03, w: 2.75, h: BH - 0.06, valign: "middle" });
  let px = X0 + 3.05;
  pills.forEach(([b, rest = ""]) => {
    const w = 0.2 + (b.length * 0.054 + rest.length * 0.047);
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: px, y: y + 0.08, w, h: 0.22, rectRadius: 0.11, fill: { color: C.page }, line: { color: C.grid, width: 0.75 } });
    T([{ text: b, options: { bold: true } }, { text: rest }], { x: px, y: y + 0.08, w, h: 0.22, fontSize: 7.5, align: "center", valign: "middle" });
    px += w + 0.08;
  });
});

T("Synthesized from the RNBT financial landscape analysis research conducted in this engagement (SACCOs, community revolving funds, EU/EIB finance, digital conservation finance, KAZA–OKACOM coordination, and the ECGC interview). Stage groupings and financing mappings are an analytical synthesis for discussion, not an official KAZA or R-NBT publication.",
  { x: X0, y: 7.08, w: 12.53, h: 0.3, fontSize: 6.5, color: C.muted });

(async () => {
  await pres.writeFile({ fileName: out });
  // colour each list's bullets to its stage colour
  const zip = await JSZip.loadAsync(fs.readFileSync(out));
  const f = "ppt/slides/slide1.xml";
  let x = await zip.file(f).async("string");
  x = x.replace(/<p:sp>(?:(?!<\/p:sp>).)*?name="list-([0-9A-F]{6})"(?:(?!<\/p:sp>).)*?<\/p:sp>/gs, (sp, col) =>
    sp.replace(/<a:br\/><a:pPr[^>]*><a:buNone\/><\/a:pPr>/g, "<a:br/>").replace(/<a:buChar /g, `<a:buClr><a:srgbClr val="${col}"/></a:buClr><a:buChar `));
  zip.file(f, x);
  fs.writeFileSync(out, await zip.generateAsync({ type: "nodebuffer", compression: "DEFLATE" }));
})();
