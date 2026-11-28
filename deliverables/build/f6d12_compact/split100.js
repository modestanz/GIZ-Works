const fs = require("fs"); const { chromium } = require("playwright");
(async () => {
  const html = fs.readFileSync("/home/user/GIZ-Works/deliverables/build/f6d12_figs/fig5.html", "utf8");
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 840, height: 800 }, deviceScaleFactor: 2 });
  await p.setContent(html); await p.waitForTimeout(150);
  await p.evaluate(() => {
    const fig = document.getElementById("fig"); const grid = fig.firstElementChild;
    const kids = [...grid.children]; const chev = kids.slice(0, 4), cols = kids.slice(4, 8);
    fig.innerHTML = "";
    [[0, 1], [2, 3]].forEach(([a, c], i) => {
      const g = document.createElement("div"); g.id = "h" + i; g.className = "grid";
      g.style.gridTemplateColumns = "repeat(2,minmax(0,1fr))"; g.style.gap = "8px"; g.style.padding = "2px 0 6px";
      [chev[a], chev[c]].forEach((e, k) => { if (a + k > 0) e.style.paddingLeft = "44px"; }); [chev[a], chev[c], cols[a], cols[c]].forEach((e) => g.appendChild(e));
      fig.appendChild(g);
    });
  });
  for (let i = 0; i < 2; i++) await (await p.$("#h" + i)).screenshot({ path: `s6_${i}.png` });
  await b.close();
})();
