// Re-stack a figure into groups (each band + its cards) and screenshot each group separately at the same width
const fs = require("fs"); const { chromium } = require("playwright");
const SRC = "/home/user/GIZ-Works/deliverables/build/f6d12_figs/";
const [,, name, colsArg, outPrefix] = process.argv; const colList = colsArg.split(",").map(Number);
(async () => {
  const html = fs.readFileSync(SRC + name + ".html", "utf8");
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 840, height: 800 }, deviceScaleFactor: 2 });
  await p.setContent(html); await p.waitForTimeout(150);
  const n = await p.evaluate((colList) => {
    const fig = document.getElementById("fig");
    const items = [...fig.querySelectorAll(".band, .card")].filter((el) => !el.parentElement.closest(".card"));
    const groups = []; let cur = null;
    for (const el of items) {
      if (el.classList.contains("band")) { cur = { band: el, cards: [] }; groups.push(cur); } else if (cur) cur.cards.push(el);
    }
    fig.innerHTML = "";
    groups.forEach((g, i) => {
      const wrap = document.createElement("div"); wrap.id = "g" + i; wrap.style.padding = "2px 0 4px";
      g.band.style.marginTop = "0"; wrap.appendChild(g.band);
      const grid = document.createElement("div"); grid.className = "grid";
      grid.style.gridTemplateColumns = `repeat(${colList[Math.min(i, colList.length - 1)]},minmax(0,1fr))`; grid.style.gap = "8px";
      g.cards.forEach((c) => { c.style.marginBottom = "0"; grid.appendChild(c); });
      wrap.appendChild(grid); fig.appendChild(wrap);
    });
    return groups.length;
  }, colList);
  for (let i = 0; i < n; i++) await (await p.$("#g" + i)).screenshot({ path: `${outPrefix}_${i}.png` });
  await b.close(); console.log(name, n, "parts");
})();
