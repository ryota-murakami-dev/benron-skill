// chart.html を画像にする：node tools/bench/shot.js <chart.html> <summary.png>
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const [src, out] = process.argv.slice(2);
  if (!src || !out) { console.error('使い方: node tools/bench/shot.js <chart.html> <summary.png>'); process.exit(1); }
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1600, height: 900 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.resolve(src));
  await (await p.$('.wrap')).screenshot({ path: out });
  await b.close();
})();
