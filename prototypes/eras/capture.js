// Exports the essay images from the live page, so the images and the page share one drawing.
//   NODE_PATH=$(npm root -g) node capture.js [outdir]
// Needs Playwright with Chromium. Writes eras.png, the 16:9 sheet at 1920 x 1080, and eras.svg,
// an editable copy with real text and its colours written in.
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const out = process.argv[2] || __dirname;
const page = 'file://' + path.join(__dirname, 'index.html');
const SHOTS = [
  { file: 'eras.png', w: 860, scale: 1920 / 860 },
];
(async () => {
  const exe = fs.existsSync('/opt/pw-browsers/chromium') ? '/opt/pw-browsers/chromium' : undefined;
  const b = await chromium.launch({ executablePath: exe });
  for (const s of SHOTS) {
    const p = await b.newPage({ viewport: { width: s.w, height: 900 }, deviceScaleFactor: s.scale, colorScheme: 'light' });
    await p.goto(page + '?capture');
    await p.evaluate(() => document.fonts.ready);
    await p.waitForTimeout(400);
    await (await p.$('#scene')).screenshot({ path: path.join(out, s.file), omitBackground: false });
    const svg = await p.evaluate(() => {
      // copy the drawing with its computed styles written onto each element, so it stands alone
      const src = document.getElementById('scene');
      const copy = src.cloneNode(true);
      const props = ['fill', 'fill-opacity', 'stroke', 'stroke-width', 'stroke-dasharray', 'stroke-linecap',
        'stroke-linejoin', 'opacity', 'paint-order', 'font-family', 'font-size', 'font-weight', 'letter-spacing'];
      const a = src.querySelectorAll('*'), c = copy.querySelectorAll('*');
      a.forEach((el, i) => {
        const cs = getComputedStyle(el);
        c[i].setAttribute('style', props.map(k => k + ':' + cs.getPropertyValue(k)).join(';'));
        c[i].removeAttribute('class');
        ['stroke', 'fill'].forEach(k => { if ((c[i].getAttribute(k) || '').startsWith('var(')) c[i].setAttribute(k, cs.getPropertyValue(k)); });
      });
      copy.setAttribute('xmlns', 'http://www.w3.org/2000/svg');
      copy.removeAttribute('id'); copy.removeAttribute('aria-hidden');
      const defs = copy.querySelector('defs');
      defs.insertAdjacentHTML('afterend', '<rect width="100%" height="100%" fill="#ffffff"/>');
      copy.insertAdjacentHTML('afterbegin', '<style>@import url("https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@400;500&amp;display=swap");</style>');
      return copy.outerHTML;
    });
    fs.writeFileSync(path.join(out, s.file.replace('.png', '.svg')), svg);
    await p.close();
  }
  await b.close();
})();
