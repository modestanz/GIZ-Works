const fs = require("fs");
const { Document, Packer, Paragraph, TextRun, ImageRun, AlignmentType } = require("docx");
const F = "Times New Roman";
const r = (t, o = {}) => new TextRun({ text: t, font: F, size: o.size || 22, bold: o.b, italics: o.i });
const img = fs.readFileSync("Table_B_Evidence_Map.png");
const w = 640, h = Math.round(640 * 760 / 1600);
const doc = new Document({ sections: [{
  properties: { page: { size: { width: 11906, height: 16838, orientation: "landscape" }, margin: { top: 1000, right: 1000, bottom: 1000, left: 1000 } } },
  children: [
    new Paragraph({ spacing: { after: 120 }, children: [r("Figure B: ", { b: true, size: 20 }), r("Evidence streams used in the Financial Landscape Analysis: period of collection and report chapters informed", { i: true, size: 20 })] }),
    new Paragraph({ alignment: AlignmentType.CENTER, children: [new ImageRun({ type: "png", data: img, transformation: { width: w * 1.45, height: h * 1.45 },
      altText: { title: "Evidence map for Table B", description: "Timeline and chapter matrix for evidence streams A to F of the F1-D4 Financial Landscape Analysis", name: "Figure B" } })] }),
    new Paragraph({ alignment: AlignmentType.JUSTIFIED, spacing: { before: 120 }, children: [r("Figure B summarises Table B. Bars show when each stream was collected in 2026, and filled dots show the chapters it informed. Documentary streams are shown in blue and primary data in orange. Each stream’s scale is given in words rather than drawn, because the streams are counted in different units; Table B gives the full detail.", { size: 20 })] }),
  ] }] });
Packer.toBuffer(doc).then(b => { fs.writeFileSync("Figure_B_Evidence_Map.docx", b); console.log("ok"); });
