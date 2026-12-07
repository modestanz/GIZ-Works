const fs = require("fs");
const { Document, Packer, Paragraph, TextRun, ImageRun, AlignmentType, PageBreak } = require("docx");
const F = "Times New Roman";
const r = (t, o = {}) => new TextRun({ text: t, font: F, size: o.size || 20, bold: o.b, italics: o.i });
const fig = (file, w, h, label, cap, note) => [
  new Paragraph({ spacing: { after: 120 }, children: [r(label + ": ", { b: true }), r(cap, { i: true })] }),
  new Paragraph({ alignment: AlignmentType.CENTER, children: [new ImageRun({ type: "png", data: fs.readFileSync(file), transformation: { width: 900, height: Math.round(900 * h / w) },
    altText: { title: cap, description: cap, name: label } })] }),
  new Paragraph({ alignment: AlignmentType.JUSTIFIED, spacing: { before: 120 }, children: [r(note)] }),
];
const doc = new Document({ sections: [{
  properties: { page: { size: { width: 11906, height: 16838, orientation: "landscape" }, margin: { top: 900, right: 900, bottom: 900, left: 900 } } },
  children: [
    ...fig("Table_B_Key_Numbers.png", 1600, 640, "Option 1", "The evidence base in numbers",
      "Each tile gives a stream’s headline number in its own unit. Use it as a one-glance summary beside Table B; the tiles are deliberately not compared with one another."),
    new Paragraph({ children: [new PageBreak()] }),
    ...fig("Table_B_Flow.png", 1600, 820, "Option 2", "How the evidence streams feed the analysis",
      "Each line shows that a stream informed an analytical step, based on the chapters listed in Table B. Every step draws on several streams, and the synthesis (Step 5) draws on all eight, which shows how findings were triangulated. Lines have equal weight and do not show quantity."),
  ] }] });
Packer.toBuffer(doc).then(b => { fs.writeFileSync("Table_B_Alternative_Figures.docx", b); console.log("ok"); });
