// F6-D12 merged preview: the readiness pack (Sections 1–6) with the handover meeting documentation as Annexes A–D.
// Uses the content of f6_d12_readiness.js and f6_d12_handover.js unchanged, with annex headings and references.
// Usage: node deliverables/build/f6_d12_merged.js out.docx
process.env.F6D12_MERGED = "1";
const { buildDoc } = require("./doc_lib");
const readiness = require("./f6_d12_readiness");
const handover = require("./f6_d12_handover");

(async () => {
  const body = await readiness.getChildren();
  const annexes = await handover.getChildren();
  await buildDoc({
    out: process.argv[2],
    header: "KAZA R-NBT Output 1.2 · F6-D12 Readiness Pack and Handover Meeting Documentation",
    cover: {
      title: "Output 1.2 Readiness Pack and Handover",
      subtitle: "Key Decisions, Partners and Contacts, First 100-Day Actions and Outstanding Risks, with the Handover Meeting Documentation in Annexes A–D",
      code: "F6-D12: Readiness Pack and Handover Meeting Documentation",
      codeLine: "Sections 1–6 form the readiness pack; read with the F6-D9 Consolidated Synthesis Report",
      dateLine: "November 2026",
      status: "HANDOVER VERSION",
    },
    children: [...body, ...annexes],
    toc: true,
  });
})().catch((e) => { console.error(e); process.exit(1); });
