// V2 Kullanım: TITLE='İkinci Çekmece' node araclar/v2_derle_docx.js girdi.md çıktı.docx [sayfalar.json]  (13,5 x 21 cm)
const fs = require('fs');
const d = require('docx');
const [,, inp, outp, pagesFile] = process.argv;
const pages = pagesFile && fs.existsSync(pagesFile) ? JSON.parse(fs.readFileSync(pagesFile, 'utf8')) : null;
const FONT = 'Times New Roman';
const TITLE = process.env.TITLE || 'İkinci Çekmece';
const PAGE = { size: { width: 7654, height: 11907 }, margin: { top: 1077, bottom: 1077, left: 964, right: 964, header: 567, footer: 567 } }; // 13,5 x 21 cm; 1,9 / 1,7 cm
const lines = fs.readFileSync(inp, 'utf8').split('\n');

// "..." -> “...” ; *italik* -> italik run
function smart(s) { let open = true; return s.replace(/"/g, () => (open = !open) ? '”' : '“'); }
function runs(text, base = {}) {
  const parts = smart(text).split(/(\*[^*]+\*)/g).filter(Boolean);
  return parts.map(p => p.startsWith('*') && p.endsWith('*') && p.length > 2
    ? new d.TextRun({ text: p.slice(1, -1), italics: !base.italics, ...base, font: FONT })
    : new d.TextRun({ text: p, ...base, font: FONT }));
}
const chapters = [];
const children = [];
let firstPara = true;
for (const raw of lines) {
  const l = raw.trimEnd();
  if (!l.trim()) continue;
  const h = l.match(/^# (\d+)\. (.+)$/);
  if (h) {
    chapters.push({ no: h[1], title: h[2] });
    children.push(new d.Paragraph({ children: [new d.PageBreak()] }));
    children.push(new d.Paragraph({ heading: d.HeadingLevel.HEADING_1, alignment: d.AlignmentType.CENTER,
      spacing: { before: 1800, after: 200 }, children: [new d.TextRun({ text: h[1], font: FONT, size: 32 })] }));
    children.push(new d.Paragraph({ alignment: d.AlignmentType.CENTER, spacing: { before: 0, after: 900 }, keepNext: true,
      children: [new d.TextRun({ text: h[2], font: FONT, size: 26, italics: true })] }));
    firstPara = true; continue;
  }
  if (l.trim() === '* * *') {
    children.push(new d.Paragraph({ alignment: d.AlignmentType.CENTER, spacing: { before: 240, after: 240 },
      children: [new d.TextRun({ text: '*   *   *', font: FONT })] }));
    firstPara = true; continue;
  }
  children.push(new d.Paragraph({ alignment: d.AlignmentType.JUSTIFIED,
    indent: firstPara ? undefined : { firstLine: 397 },
    spacing: { line: 300, before: 0, after: 0 }, widowControl: true, children: runs(l) }));
  firstPara = false;
}
// Başlık sayfası
const title = [
  new d.Paragraph({ alignment: d.AlignmentType.CENTER, spacing: { before: 3200, after: 400 },
    children: [new d.TextRun({ text: TITLE.toLocaleUpperCase('tr-TR'), font: FONT, size: 44, bold: true })] }),
  new d.Paragraph({ alignment: d.AlignmentType.CENTER, spacing: { after: 200 },
    children: [new d.TextRun({ text: 'Roman', font: FONT, size: 28, italics: true })] }),
];
// İçindekiler (statik; sayfa numaraları ikinci geçişte)
const toc = [new d.Paragraph({ children: [new d.PageBreak()] }),
  new d.Paragraph({ alignment: d.AlignmentType.CENTER, spacing: { before: 600, after: 600 },
    children: [new d.TextRun({ text: 'İçindekiler', font: FONT, size: 32, bold: true })] })];
chapters.forEach((c, i) => {
  const pg = pages ? String(pages[i] ?? '') : '';
  toc.push(new d.Paragraph({ spacing: { line: 360 }, tabStops: [{ type: d.TabStopType.RIGHT, position: 5700, leader: 'dot' }],
    children: [new d.TextRun({ text: `${c.no}. ${c.title}`, font: FONT }), new d.TextRun({ text: `\t${pg}`, font: FONT })] }));
});
const doc = new d.Document({
  creator: '', title: TITLE, description: 'Roman', language: 'tr-TR',
  styles: {
    default: { document: { run: { font: FONT, size: 21, language: { value: 'tr-TR' } } } },
    paragraphStyles: [{ id: 'Heading1', name: 'Heading 1', basedOn: 'Normal', next: 'Normal', quickFormat: true,
      run: { font: FONT, size: 32 }, paragraph: { spacing: { before: 1800, after: 200 }, keepNext: true, outlineLevel: 0 } }],
  },
  sections: [
    { properties: { page: PAGE }, children: [...title, ...toc] },
    { properties: { page: { ...PAGE, pageNumbers: { start: 1 } } },
      headers: { default: new d.Header({ children: [new d.Paragraph({ alignment: d.AlignmentType.CENTER,
        children: [new d.TextRun({ text: TITLE, font: FONT, size: 16, italics: true })] })] }) },
      footers: { default: new d.Footer({ children: [new d.Paragraph({ alignment: d.AlignmentType.CENTER,
        children: [new d.TextRun({ children: [d.PageNumber.CURRENT], font: FONT, size: 18 })] })] }) },
      children: children.slice(1) }, // ilk PageBreak'e gerek yok (yeni bölüm)
  ],
});
d.Packer.toBuffer(doc).then(b => { fs.writeFileSync(outp, b); console.log('yazıldı', outp, chapters.length, 'bölüm'); });
