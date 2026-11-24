// Kullanım: node araclar/derle_docx.js teslim/EMANET_GOLGE.md teslim/EMANET_GOLGE.docx [sayfalar.json]
const fs = require('fs');
const d = require('docx');
const [,, inp, outp, pagesFile] = process.argv;
const pages = pagesFile && fs.existsSync(pagesFile) ? JSON.parse(fs.readFileSync(pagesFile, 'utf8')) : null;
const FONT = 'Times New Roman';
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
      spacing: { before: 2400, after: 240 }, children: [new d.TextRun({ text: h[1], font: FONT, size: 36 })] }));
    children.push(new d.Paragraph({ alignment: d.AlignmentType.CENTER, spacing: { before: 0, after: 1200 },
      children: [new d.TextRun({ text: h[2], font: FONT, size: 30, italics: true })] }));
    firstPara = true; continue;
  }
  if (l.trim() === '* * *') {
    children.push(new d.Paragraph({ alignment: d.AlignmentType.CENTER, spacing: { before: 240, after: 240 },
      children: [new d.TextRun({ text: '*   *   *', font: FONT })] }));
    firstPara = true; continue;
  }
  children.push(new d.Paragraph({ alignment: d.AlignmentType.JUSTIFIED,
    indent: firstPara ? undefined : { firstLine: 567 },
    spacing: { line: 360, before: 0, after: 0 }, children: runs(l) }));
  firstPara = false;
}
// Başlık sayfası
const title = [
  new d.Paragraph({ alignment: d.AlignmentType.CENTER, spacing: { before: 4000, after: 400 },
    children: [new d.TextRun({ text: 'EMANET GÖLGE', font: FONT, size: 56, bold: true })] }),
  new d.Paragraph({ alignment: d.AlignmentType.CENTER, spacing: { after: 200 },
    children: [new d.TextRun({ text: 'Roman', font: FONT, size: 28, italics: true })] }),
];
// İçindekiler (statik; sayfa numaraları ikinci geçişte)
const toc = [new d.Paragraph({ children: [new d.PageBreak()] }),
  new d.Paragraph({ alignment: d.AlignmentType.CENTER, spacing: { before: 600, after: 600 },
    children: [new d.TextRun({ text: 'İçindekiler', font: FONT, size: 32, bold: true })] })];
chapters.forEach((c, i) => {
  const pg = pages ? String(pages[i] ?? '') : '';
  toc.push(new d.Paragraph({ spacing: { line: 360 }, tabStops: [{ type: d.TabStopType.RIGHT, position: 9000, leader: 'dot' }],
    children: [new d.TextRun({ text: `${c.no}. ${c.title}`, font: FONT }), new d.TextRun({ text: `\t${pg}`, font: FONT })] }));
});
const doc = new d.Document({
  creator: '', title: 'Emanet Gölge', description: 'Roman', language: 'tr-TR',
  styles: {
    default: { document: { run: { font: FONT, size: 24, language: { value: 'tr-TR' } } } },
    paragraphStyles: [{ id: 'Heading1', name: 'Heading 1', basedOn: 'Normal', next: 'Normal', quickFormat: true,
      run: { font: FONT, size: 36 }, paragraph: { spacing: { before: 2400, after: 240 }, keepNext: true, outlineLevel: 0 } }],
  },
  sections: [
    { properties: { page: { margin: { top: 1418, bottom: 1418, left: 1418, right: 1418 } } }, children: [...title, ...toc] },
    { properties: { page: { margin: { top: 1418, bottom: 1418, left: 1418, right: 1418 }, pageNumbers: { start: 1 } } },
      headers: { default: new d.Header({ children: [new d.Paragraph({ alignment: d.AlignmentType.CENTER,
        children: [new d.TextRun({ text: 'Emanet Gölge', font: FONT, size: 18, italics: true })] })] }) },
      footers: { default: new d.Footer({ children: [new d.Paragraph({ alignment: d.AlignmentType.CENTER,
        children: [new d.TextRun({ children: [d.PageNumber.CURRENT], font: FONT, size: 20 })] })] }) },
      children: children.slice(1) }, // ilk PageBreak'e gerek yok (yeni bölüm)
  ],
});
d.Packer.toBuffer(doc).then(b => { fs.writeFileSync(outp, b); console.log('yazıldı', outp, chapters.length, 'bölüm'); });
