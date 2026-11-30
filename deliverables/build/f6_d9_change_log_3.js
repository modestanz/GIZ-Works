// F6-D9 change log: submitted draft of 26 Nov 2026 -> aligned draft (consistency with the final F6-D11 and F6-D12)
const { Paragraph, TextRun } = require("docx");
const { makeKit, buildDoc } = require("./doc_lib");
const K = makeKit();
const { P, H1, B, table, SRC } = K;

const fills = { Addition: "E2EFDA", Correction: "FCE4D6", Renumbering: "EDEDED", Consistency: "DDEBF7" };
const row = (cells) => ({ cells, fills: cells.map((c, i) => (i === 3 ? fills[c] : undefined)) });

const children = [
  new Paragraph({ spacing: { after: 60 }, children: [new TextRun({ text: "F6-D9 Consolidated Synthesis Report: Change Log", bold: true, size: 36, color: "1F4E5F" })] }),
  new Paragraph({ spacing: { after: 60 }, children: [new TextRun({ text: "Aligned draft against the submitted draft of 26 November 2026", italics: true, size: 24 })] }),
  new Paragraph({ spacing: { after: 240 }, children: [new TextRun({ text: "KAZA R-NBT · Output 1.2 Access to Finance · November 2026", size: 18 })] }),

  H1("1. Versions compared"),
  P("This log records the changes between the submitted draft of 26 November 2026 and the aligned draft, which has the same file name ending in “_aligned”. The two files were compared paragraph by paragraph, including every table and figure. All other text, tables and figures are unchanged, including the author’s edit to Annex D (the Sustainable Finance Coalition row names WWF-US and the KAZA Conservation Trust Fund)."),
  ...table("Versions compared", ["Version", "Pages (total)", "Main text (excluding annexes)", "Annexes"], [2900, 1700, 3046, 2100], [
    ["Submitted draft, 26 November 2026", "38", "29 pages (pages 4–32)", "A–E"],
    ["Aligned draft", "38", "29 pages (pages 4–32), unchanged", "A–E"],
  ]),
  P("Page counts are from a PDF rendering and may differ by a page in Word."),

  H1("2. Summary"),
  P("The changes align the report with the final F6-D11 summary pack and F6-D12 readiness pack. Three things change: **the platform cycle** reads every four months throughout, as the executive summary already says; **the RTFF in Botswana** is no longer framed as Route A or Route B, and the inclusion of Chobe (Kasane) as a market through which products from Maun–Chobe are channelled is presented as a proposal that the KAZA Secretariat decides, with GIZ support; and **the project extension to mid-2029** is taken out of the decisions for this assignment, as a GIZ internal matter. The contents page is refreshed and one typing slip is corrected."),

  H1("3. Change log"),
  P("Table 2 lists each change, its location in the aligned draft and its type."),
  ...table("Changes in the aligned draft", ["#", "Location", "Change", "Type"], [450, 1950, 5996, 1350], [
    row(["1", "Section 5.1, Structure", "“A quarterly cycle timed to the season” becomes “A cycle every four months, timed to the season”. The cycle has three sessions a year (low season, pre-season deal day, peak season), so it runs every four months, as the executive summary already says.", "Consistency"]),
    row(["2", "Section 5.1, Table 13 (formats)", "Format “Quarterly deal days” renamed “Deal days every four months”.", "Consistency"]),
    row(["3", "Section 6.2, Table 17 (indicator A1, target)", "Target “Quarterly cycle in each active area” becomes “A cycle every four months in each active area”. Reporting frequencies (“quarterly” for event reports, portfolio and grant data) are unchanged: they are reporting periods, not the platform cycle.", "Consistency"]),
    row(["4", "Section 7.1, Season one", "“quarterly deal days” becomes “deal days every four months”.", "Consistency"]),
    row(["5", "Figures 4 and 7", "Figure 4 (strategic framework): “One platform per intervention area, quarterly and timed to the season” becomes “every four months and timed to the season”. Figure 7 (roadmap), Activity 1.2.1 bar: “Quarterly cycle” becomes “Every four months”. Nothing else in either figure changes. Figure 9 still shows quarterly coordination meetings with the TUI Care Foundation and development partners; that is a meeting frequency, not the platform cycle, and is unchanged.", "Consistency"]),
    row(["6", "Executive summary (RTFF bullet), Section 2.6, Table 16 (PA2), Section 7.2, Table 19, Annex A (Table 20)", "The RTFF route in Botswana is no longer framed as Route A or Route B. The proposal is to include Chobe (Kasane) in the RTFF pilot as a market through which products from Maun–Chobe are channelled; the KAZA Secretariat decides, with GIZ support. Executive summary: “a Botswana route is conditional” becomes “Chobe (Kasane) is proposed as a market through which products from Maun–Chobe are channelled, for the KAZA Secretariat to decide with GIZ support”, keeping the note on the borrower-protection check. Section 2.6: the Route A / Route B sentence is replaced by the same proposal. Table 16, PA2: “RTFF only under Route A, otherwise referral to national channels (Route B)” becomes “RTFF if the Chobe (Kasane) proposal is taken up, otherwise referral to national channels”. Section 7.2: “with the RTFF only if a Botswana route is confirmed” becomes “with the RTFF if the Chobe (Kasane) proposal is taken up”. Table 19: the risk becomes “Chobe (Kasane) proposal not taken up, leaving PA2 without the RTFF”, with “seek an early KAZA Secretariat decision on the proposal, with GIZ support” in place of “decide Route B resources early”. Table 20: “especially under Route B” removed from the Youth Development Fund row.", "Consistency"]),
    row(["7", "Executive summary (Decisions needed now), Section 7.7", "The Botswana route and the project extension to mid-2029 are removed from the decisions needed now. In the immediate next steps, “request the extension to mid-2029” becomes “note the Chobe (Kasane) proposal for the KAZA Secretariat’s decision”. The extension is a GIZ internal matter, outside this assignment; the report still notes that it is being sought and that the roadmap depends on it (Executive summary, Sections 1.4 and 7.1, Table 19).", "Consistency"]),
    row(["8", "Contents", "The contents page still listed the deleted Section 2.7 and older titles and page numbers. The 2.7 entry is removed, entries now match the headings in the body (for example “2.3 Where Each Partner State Can Start”) and page numbers are updated.", "Consistency"]),
    row(["9", "Section 2.6", "Double full stop after “payment within one to two weeks” corrected.", "Correction"]),
  ]),

  H1("4. Points to check"),
  ...B([
    "**Platform cycle.** If “quarterly” was kept on purpose in the submitted draft, changes 1–5 can be reversed; the executive summary, which already says “every four months”, would then need to change to match.",
    "**Chobe (Kasane) proposal.** The report presents it as a proposal for the KAZA Secretariat to decide, with GIZ support. Record the decision, its date and a source code in Section 2.6 once it is taken.",
    "**Contents page numbers.** Page numbers follow a PDF rendering; Word may place some headings a page later. Right-click the contents and choose Update Field before final submission.",
  ]),
  SRC("Sources: F6-D9 submitted draft of 26 November 2026 and the aligned draft; F6-D11 summary pack and F6-D12 readiness pack (final versions)."),
];

buildDoc({ out: process.argv[2], header: "KAZA R-NBT · F6-D9 Consolidated Synthesis Report: Change Log", cover: null, children, toc: false });
