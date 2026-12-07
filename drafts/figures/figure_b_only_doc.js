const fs = require("fs");
const { Document, Packer, Paragraph, TextRun, ImageRun, AlignmentType } = require("docx");
const F = "Times New Roman";
const cap = "The evidence base and how it feeds the analysis";
const doc = new Document({ sections: [{
  properties: { page: { size: { width: 11906, height: 16838, orientation: "landscape" }, margin: { top: 800, right: 800, bottom: 800, left: 800 } } },
  children: [
    new Paragraph({ spacing: { after: 120 }, children: [new TextRun({ text: "Figure B: ", font: F, size: 20, bold: true }), new TextRun({ text: cap, font: F, size: 20, italics: true })] }),
    new Paragraph({ alignment: AlignmentType.CENTER, children: [new ImageRun({ type: "png", data: fs.readFileSync("Table_B_Combined.png"),
      transformation: { width: 900, height: Math.round(900 * 975 / 1600) },
      altText: { title: cap, description: "Eight evidence streams with their headline numbers, linked to the analytical steps and report chapters they informed", name: "Figure B" } })] }),
  ] }] });
Packer.toBuffer(doc).then(b => { fs.writeFileSync("Figure_B.docx", b); console.log("ok"); });
