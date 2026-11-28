const fs = require("fs"); const { chromium } = require("playwright");
(async () => {
  const html = fs.readFileSync("/home/user/GIZ-Works/deliverables/build/f6d12_figs/figInd.html", "utf8");
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 840, height: 800 }, deviceScaleFactor: 2 });
  await p.setContent(html); await p.waitForTimeout(150);
  const boxes = await p.evaluate(() => [...document.getElementById("fig").children].map((e) => { const r = e.getBoundingClientRect(); return [r.top, r.bottom, e.className]; }));
  console.log(boxes);
  const fig = await (await p.$("#fig")).boundingBox();
  // children: layer, arrow, layer, arrow, layer, rules card -> part 0 = layers 1-2, part 1 = arrow 2 + layer 3 + rules
  const cut = boxes[3][0];
  await p.screenshot({ path: "sInd_0.png", clip: { x: fig.x, y: fig.y, width: fig.width, height: cut - fig.y } });
  await p.screenshot({ path: "sInd_1.png", clip: { x: fig.x, y: cut, width: fig.width, height: fig.y + fig.height - cut } });
  await b.close();
})();
