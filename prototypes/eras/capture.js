// Exports the essay image from the page, so the image and the page are the same HTML.
//   NODE_PATH=$(npm root -g) node capture.js [outdir]
// Needs Playwright with Chromium. Writes eras.png, the 1200 x 675 sheet at 1920 x 1080.
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const out = process.argv[2] || __dirname;
(async () => {
  const exe = fs.existsSync('/opt/pw-browsers/chromium') ? '/opt/pw-browsers/chromium' : undefined;
  const b = await chromium.launch({ executablePath: exe });
  const p = await b.newPage({ viewport: { width: 1200, height: 675 }, deviceScaleFactor: 1.6, colorScheme: 'light' });
  await p.goto('file://' + path.join(__dirname, 'index.html') + '?capture');
  await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(300);
  await (await p.$('#sheet')).screenshot({ path: path.join(out, 'eras.png') });
  await b.close();
})();
