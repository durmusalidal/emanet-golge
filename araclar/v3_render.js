// V3: HTML -> PDF (Chromium, CSS @page). Kullanım: node v3_render.js girdi.html cikti.pdf
const {chromium} = require('playwright');
const path = require('path');
(async () => {
  const [inp, out] = process.argv.slice(2);
  const b = await chromium.launch();
  const p = await b.newPage();
  await p.goto('file://' + path.resolve(inp), {waitUntil: 'load'});
  await p.evaluate(() => document.fonts.ready);
  await p.pdf({path: out, preferCSSPageSize: true, printBackground: true});
  await b.close();
})();
