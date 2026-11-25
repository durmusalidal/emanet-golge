// Kitap üretimi DOCX (v3_derle_docx.js'ten türetildi). Yazar Hakkında yok.
// Kullanım: node araclar/uretim_docx.js girdi.md çıktı.docx [kitap|musvedde] [onsoz.md|yok]
//  kitap: yarım başlık, boş, iç kapak, künye, ithaf, boş, [önsöz, boş], bölümler (ilk bölüm PDF'teki sayfa numarasıyla başlar)
//  musvedde: kapak sayfası (yazar, ad, tür, yaklaşık sözcük sayısı), ithaf, bölümler; önsöz yok (yazar onayı bekliyor)
// Eski açıklama:
//  kitap    : 13,5 x 21 cm, EB Garamond, vintage iç tasarımın düzenlenebilir karşılığı
//              (ithaf, geçici künye, "BÖLÜM I" + italik başlık, sol/sağ sayfa başlıkları, sonda yazar hakkında)
//  musvedde : A4, Times New Roman 12, 1,5 satır aralığı; yayınevine sunum için düz müsvedde
const fs = require('fs');
const path = require('path');
const d = require('docx');
const [,, inp, outp, mode = 'kitap', onsozYol = 'yok'] = process.argv;
const ROOT = path.resolve(__dirname, '..');
const ONAY = path.join(ROOT, 'referanslar/chatgpt_v3/02_ONAYLI_METINLER');
const oku = f => fs.readFileSync(path.join(ONAY, f), 'utf8');
const KITAP = mode === 'kitap';
const FONT = KITAP ? 'EB Garamond' : 'Times New Roman';
const SIZE = KITAP ? 22 : 24; // yarım punto
const YAZAR = 'Durmuş Ali Dal', BASLIK = 'İkinci Çekmece';
const PAGE = KITAP
  ? { size: { width: 7654, height: 11907 }, margin: { top: 1077, bottom: 1190, left: 964, right: 964, header: 624, footer: 567 } }
  : { size: { width: 11906, height: 16838 }, margin: { top: 1418, bottom: 1418, left: 1418, right: 1418, header: 708, footer: 708 } };
const LINE = KITAP ? 300 : 360;
const ROMA = ['', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI', 'XII', 'XIII', 'XIV', 'XV', 'XVI', 'XVII', 'XVIII', 'XIX', 'XX'];

function smart(s) { let open = true; return s.replace(/"/g, () => (open = !open) ? '”' : '“').replace(/'/g, '’'); }
function runs(text, base = {}) {
  return smart(text).split(/(\*[^*]+\*)/g).filter(Boolean).map(p =>
    p.startsWith('*') && p.endsWith('*') && p.length > 2
      ? new d.TextRun({ text: p.slice(1, -1), ...base, italics: !base.italics, font: FONT })
      : new d.TextRun({ text: p, ...base, font: FONT }));
}
const P = (o) => new d.Paragraph(o);
const ortala = (text, o = {}, r = {}) => P({ alignment: d.AlignmentType.CENTER, ...o, children: [new d.TextRun({ text, font: FONT, ...r })] });
const sayfaSonu = () => P({ children: [new d.PageBreak()] });
const SUS = KITAP ? '———  ❦  ———' : '*   *   *';

// Ön sayfalar
const on = [];
const bosSayfa = () => { on.push(P({ children: [] })); on.push(sayfaSonu()); };
const kunye = oku('KUNYE_TASLAK.md').split('\n').map(s => s.trim()).filter(s => s && !s.startsWith('<!--'));
kunye[0] = kunye[0].replace(/^#\s*/, '');
const ONSOZ = onsozYol !== 'yok' ? fs.readFileSync(onsozYol, 'utf8').split(/\n\s*\n/).map(s => s.trim()).filter(Boolean) : null;
if (KITAP) {
  on.push(ortala(BASLIK, { spacing: { before: 3000 } }, { size: 42, italics: true }));
  on.push(sayfaSonu());
  bosSayfa();
  on.push(ortala(YAZAR, { spacing: { before: 2600, after: 500 } }, { size: 26 }));
  on.push(ortala(BASLIK, { spacing: { after: 400 } }, { size: 64, italics: true }));
  on.push(ortala('R O M A N', { spacing: { after: 300 } }, { size: 17 }));
  on.push(sayfaSonu());
  on.push(P({ spacing: { before: 0, after: 0, line: 7600, lineRule: d.LineRuleType.EXACT }, children: [new d.TextRun({ text: '', font: FONT })] }));
  kunye.forEach((s, i) => on.push(P({ spacing: { after: 60 }, children: [new d.TextRun({ text: s, font: FONT, size: i === 0 ? SIZE - 2 : SIZE - 5 })] })));
  on.push(sayfaSonu());
  on.push(ortala(oku('ITHAF.md').trim(), { spacing: { before: 3000 } }, { italics: true }));
  on.push(sayfaSonu());
  if (ONSOZ) {
    bosSayfa();
    on.push(P({ alignment: d.AlignmentType.CENTER, spacing: { before: 1500, after: 200 }, children: [new d.TextRun({ text: 'Önsöz', font: FONT, size: 30, italics: true })] }));
    on.push(ortala(SUS, { spacing: { after: 400 } }, { size: 16 }));
    ONSOZ.forEach((b, i) => on.push(P({ alignment: d.AlignmentType.JUSTIFIED, indent: i ? { firstLine: 397 } : undefined, spacing: { line: LINE }, children: runs(b.replace(/\n/g, ' ')) })));
  }
} else {
  const kel = (fs.readFileSync(inp, 'utf8').replace(/^#.*$/gm, '').replace(/\* \* \*/g, '').match(/[0-9A-Za-zÇĞİÖŞÜçğıöşüÂâÎîÛû'’]+/g) || []).length;
  const yuv = Math.round(kel / 100) * 100;
  on.push(ortala(YAZAR, { spacing: { before: 3600, after: 500 } }, { size: 28 }));
  on.push(ortala(BASLIK, { spacing: { after: 400 } }, { size: 56, italics: true }));
  on.push(ortala('Roman', { spacing: { after: 300 } }, { size: 24 }));
  on.push(ortala(`Yaklaşık ${yuv.toLocaleString('tr-TR')} sözcük · 20 bölüm`, { spacing: { before: 600 } }, { size: 22 }));
  on.push(sayfaSonu());
  on.push(ortala(oku('ITHAF.md').trim(), { spacing: { before: 4000 } }, { italics: true }));
}

// Gövde
const govde = [];
let ilk = true, bolumSay = 0;
for (const raw of fs.readFileSync(inp, 'utf8').split('\n')) {
  const l = raw.trimEnd();
  if (!l.trim()) continue;
  const h = l.match(/^# (\d+)\. (.+)$/);
  if (h) {
    bolumSay++;
    // sayfa başındaki 'önce boşluk' bazı uygulamalarda yok sayılır; sabit yükseklikli boş paragraf kullanılır
    govde.push(P({ pageBreakBefore: bolumSay > 1, spacing: { before: 0, after: 0, line: KITAP ? 2200 : 2400, lineRule: d.LineRuleType.EXACT }, children: [new d.TextRun({ text: '', font: FONT })] }));
    govde.push(P({ heading: d.HeadingLevel.HEADING_1, alignment: d.AlignmentType.CENTER, keepNext: true,
      spacing: { before: 0, after: 160 },
      children: [new d.TextRun({ text: `BÖLÜM ${ROMA[+h[1]]}`, font: FONT, size: KITAP ? 17 : 24, characterSpacing: KITAP ? 60 : 0 })] }));
    govde.push(P({ alignment: d.AlignmentType.CENTER, keepNext: true, spacing: { after: KITAP ? 140 : 600 },
      children: [new d.TextRun({ text: h[2], font: FONT, size: KITAP ? 38 : 28, italics: true })] }));
    if (KITAP) govde.push(ortala(SUS, { keepNext: true, spacing: { after: 700 } }, { size: 16 }));
    ilk = true; continue;
  }
  if (l.trim() === '* * *') {
    govde.push(ortala(SUS, { spacing: { before: 200, after: 200 }, keepNext: true }, { size: KITAP ? 16 : SIZE }));
    ilk = true; continue;
  }
  govde.push(P({ alignment: KITAP ? d.AlignmentType.JUSTIFIED : d.AlignmentType.LEFT,
    indent: ilk ? undefined : { firstLine: KITAP ? 397 : 567 },
    spacing: { line: LINE, before: 0, after: 0 }, widowControl: true, children: runs(l) }));
  ilk = false;
}
const basP = (t) => P({ alignment: d.AlignmentType.CENTER, border: KITAP ? { bottom: { style: d.BorderStyle.SINGLE, size: 2, color: '888888', space: 2 } } : undefined,
  children: [new d.TextRun({ text: t, font: FONT, size: 17, italics: true })] });
const folyo = new d.Footer({ children: [P({ alignment: d.AlignmentType.CENTER, children: [new d.TextRun({ children: [d.PageNumber.CURRENT], font: FONT, size: 17 })] })] });
const doc = new d.Document({
  creator: YAZAR, title: BASLIK, description: 'Roman', language: 'tr-TR',
  evenAndOddHeaderAndFooters: KITAP,
  styles: {
    default: { document: { run: { font: FONT, size: SIZE, language: { value: 'tr-TR' } } } },
    paragraphStyles: [{ id: 'Heading1', name: 'Heading 1', basedOn: 'Normal', next: 'Normal', quickFormat: true,
      run: { font: FONT, size: 17 }, paragraph: { keepNext: true, outlineLevel: 0 } }],
  },
  sections: [
    { properties: { page: PAGE, titlePage: false }, children: on },
    { properties: { page: { ...PAGE, pageNumbers: { start: KITAP ? (ONSOZ ? 9 : 7) : 1 } }, type: KITAP ? d.SectionType.ODD_PAGE : d.SectionType.NEXT_PAGE },
      headers: KITAP ? { default: new d.Header({ children: [basP(BASLIK)] }), even: new d.Header({ children: [basP(YAZAR)] }) }
                     : { default: new d.Header({ children: [P({ alignment: d.AlignmentType.RIGHT, children: [new d.TextRun({ text: `${YAZAR} / ${BASLIK}`, font: FONT, size: 20 })] })] }) },
      footers: KITAP ? { default: folyo, even: folyo } : { default: folyo },
      children: govde },
  ],
});
d.Packer.toBuffer(doc).then(b => { fs.writeFileSync(outp, b); console.log('yazıldı', outp, bolumSay, 'bölüm,', mode); });
