const fs = require("fs");
const { Document, Packer, Paragraph, TextRun, ImageRun, AlignmentType } = require("docx");
const F = "Times New Roman";
const r = (t, o = {}) => new TextRun({ text: t, font: F, size: o.size || 20, bold: o.b, italics: o.i });
const cap = "The evidence base and how it feeds the analysis";
const doc = new Document({ sections: [{
  properties: { page: { size: { width: 11906, height: 16838, orientation: "landscape" }, margin: { top: 800, right: 900, bottom: 800, left: 900 } } },
  children: [
    new Paragraph({ spacing: { after: 100 }, children: [r("Figure B: ", { b: true }), r(cap, { i: true })] }),
    new Paragraph({ alignment: AlignmentType.CENTER, children: [new ImageRun({ type: "png", data: fs.readFileSync("Table_B_Combined.png"), transformation: { width: 820, height: 500 },
      altText: { title: cap, description: "Eight evidence streams with their headline numbers, linked to the analytical steps and chapters they informed", name: "Figure B" } })] }),
    new Paragraph({ alignment: AlignmentType.JUSTIFIED, spacing: { before: 100 }, children: [r("Figure B summarises Table B. Each card gives a stream’s headline number in its own unit, and each line shows a step the stream informed. Every step draws on several streams, and the synthesis draws on all eight.")] }),
  ] }] });
Packer.toBuffer(doc).then(b => { fs.writeFileSync("Figure_B_Combined.docx", b); console.log("ok"); });
