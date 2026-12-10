// Renders a model exam file to two print-ready PDFs: a student booklet (with answer space under each free-response
// part) and a teacher key. Math is typeset with KaTeX.
//
//   npm install --prefix /some/scratch/dir katex@0.16.11
//   KATEX_DIR=/some/scratch/dir/node_modules/katex node tools/model_exam_pdf.js data/model-exams/ap-calculus-bc-u4-test1.json
//
// Output: docs/model-exams/<series>/<label>/ (for example ap-calculus-bc-u4/test-1/) student-booklet.pdf and teacher-key.pdf. Uses the Playwright that the test suite
// already uses. The JSON file is the source of truth.
const fs = require('fs'), path = require('path'), os = require('os');
const ROOT = path.join(__dirname, '..');
const KATEX_DIR = process.env.KATEX_DIR || path.join(ROOT, 'node_modules', 'katex');
const katex = require(KATEX_DIR);
const { chromium } = require('playwright');

const esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
// Math is typeset with KaTeX; punctuation right after a formula stays on the formula's line.
const tex = s => {
  const segs = s.split('$'); let out = '';
  for (let i = 0; i < segs.length; i++) {
    if (i % 2 === 0) { out += esc(segs[i]); continue; }
    const punct = (segs[i + 1] || '').match(/^[.,;:?)]+/);
    const math = katex.renderToString(segs[i], { throwOnError: true });
    if (punct) { out += '<span style="white-space:nowrap">' + math + esc(punct[0]) + '</span>'; segs[i + 1] = segs[i + 1].slice(punct[0].length); }
    else out += math;
  }
  return out;
};
const pts = n => n + (n === 1 ? ' point' : ' points');
const L = 'ABCD';
const table = tb => '<table class="data"><tr>' + tb.columns.map(c => '<th>' + tex(c) + '</th>').join('') + '</tr>' +
  tb.rows.map(r => '<tr>' + r.map((c, i) => (i === 0 && tb.rows.length === 1 ? '<th>' : '<td>') + tex(c) + (i === 0 && tb.rows.length === 1 ? '</th>' : '</td>')).join('') + '</tr>').join('') + '</table>';

function header(e, kind) {
  const [mc, fr] = e.sections, tm = e.suggestedTimeMinutes;
  return `<header><p class="kind">${esc(kind)}</p><h1>${esc(e.title)}</h1>
  <table class="info"><tr><th>Section</th><th>Questions</th><th>Points</th><th>${esc(e.timeLabel || 'Suggested time')}</th></tr>
  <tr><td>${esc(mc.title)}</td><td>${mc.questions.length}</td><td>${mc.points}</td><td>${tm.multipleChoice} min</td></tr>
  <tr><td>${esc(fr.title)}</td><td>${fr.questions.length}</td><td>${fr.points}</td><td>${tm.freeResponse} min</td></tr>
  <tr class="tot"><td>Total</td><td>${mc.questions.length + fr.questions.length}</td><td>${e.totalPoints}</td><td>${tm.total} min</td></tr></table>
  <p class="calc"><b>Calculator:</b> ${esc(e.calculator)}.</p></header>`;
}

function student(e) {
  const [mc, fr] = e.sections;
  let h = header(e, 'Student booklet') + '<p class="name">Name ________________________________ &nbsp; Date ______________ &nbsp; Period _______</p>';
  h += `<section><h2>${esc(mc.title)} <span>(${pts(mc.points)})</span></h2><p class="dir">${tex(mc.directions)}</p>`;
  for (const q of mc.questions) h += `<div class="q mc"><p><b>${q.number}.</b> ${tex(q.stem)}</p><ol class="ch">` + q.choices.map((c, i) => `<li><b>(${L[i]})</b> ${tex(c)}</li>`).join('') + '</ol></div>';
  h += `</section><section class="fr"><h2>${esc(fr.title)} <span>(${pts(fr.points)})</span></h2><p class="dir">${tex(fr.directions)}</p>`;
  for (const q of fr.questions) {
    h += `<div class="frq"><h3>Question ${q.number} <span>(${pts(q.points)})</span></h3><p>${tex(q.stem)}</p>` + (q.table ? table(q.table) : '');
    for (const p of q.parts) h += `<div class="part"><p>${p.label ? '<b>(' + p.label + ')</b> ' : ''}${tex(p.prompt)} <i>(${pts(p.points)})</i></p><div class="work" style="height:${p.points >= 3 ? 70 : p.points === 2 ? 52 : 38}mm"></div></div>`;
    h += '</div>';
  }
  return h + '</section>';
}

function key(e) {
  const [mc, fr] = e.sections;
  let h = header(e, 'Teacher key and scoring guidelines: do not distribute to students');
  h += `<section><h2>Answer key: ${esc(mc.title)}</h2><table class="info"><tr><th>Question</th>` + mc.questions.map(q => `<td>${q.number}</td>`).join('') +
    '</tr><tr><th>Answer</th>' + mc.questions.map(q => `<td><b>${L[q.correctAnswer]}</b></td>`).join('') + '</tr><tr><th>Topic</th>' +
    mc.questions.map(q => `<td>${q.topic}</td>`).join('') + '</tr></table>';
  for (const q of mc.questions) h += `<div class="q"><p><b>${q.number}. Answer (${L[q.correctAnswer]})</b> <i>(topic ${q.topic}, skill ${q.skill})</i></p><p>${tex(q.explanation)}</p><ul>` +
    q.choiceExplanations.map((c, i) => c ? `<li><b>(${L[i]})</b> ${tex(c)}</li>` : '').join('') + '</ul></div>';
  h += `</section><section class="fr"><h2>Solutions and scoring guidelines: ${esc(fr.title)}</h2>`;
  for (const q of fr.questions) {
    h += `<div class="frq key"><h3>Question ${q.number}: ${esc(q.title)} <span>(${pts(q.points)})</span></h3><p>${tex(q.stem)}</p>` + (q.table ? table(q.table) : '');
    for (const p of q.parts) h += `<div class="part"><p>${p.label ? '<b>(' + p.label + ')</b> ' : ''}${tex(p.prompt)} <i>(${pts(p.points)}; topic ${p.topic}, skill ${p.skill})</i></p>
      <p class="sol"><b>Solution.</b> ${tex(p.solution)}</p><table class="rubric">` + p.scoring.map(s => `<tr><td class="p">${pts(s.points)}</td><td>${tex(s.criterion)}</td></tr>`).join('') +
      '</table>' + (p.scoringNotes || []).map(n => `<p class="note"><b>Note:</b> ${tex(n)}</p>`).join('') + '</div>';
    h += '</div>';
  }
  h += '<div class="frq"><h3>Coverage of Unit 4 topics</h3><table class="info"><tr><th>Topic</th><th>Points</th></tr>' +
    e.blueprint.map(b => `<tr><td>${b.topic} ${esc(b.name)}</td><td>${b.points}</td></tr>`).join('') + `<tr class="tot"><td>Total</td><td>${e.totalPoints}</td></tr></table>
    <p class="note"><b>Framework:</b> ${esc(e.framework.source)}.</p>` + e.framework.scopeNotes.map(n => `<p class="note">${esc(n)}</p>`).join('') +
    `<p class="note"><b>Rights:</b> ${esc(e.licenseOrRights)}</p><p class="note"><b>Review status:</b> ${esc(e.reviewStatus)}</p></div>`;
  return h + '</section>';
}

const CSS = (katexCss) => katexCss + `
@page { size: Letter; margin: 16mm 16mm 18mm; }
body { font: 10.5pt/1.45 Georgia, "Times New Roman", serif; color: #111; }
h1 { font-size: 16pt; margin: 2mm 0 3mm; } h2 { font-size: 13pt; border-bottom: 1.5px solid #111; padding-bottom: 1mm; margin: 6mm 0 2mm; }
h2 span, h3 span { font-weight: normal; font-size: 10pt; } h3 { font-size: 11.5pt; margin: 0 0 2mm; }
.kind { font: 600 9pt/1 Arial, sans-serif; letter-spacing: .06em; text-transform: uppercase; color: #444; margin: 0; }
table { border-collapse: collapse; margin: 2mm 0 3mm; } th, td { border: 1px solid #555; padding: 1.2mm 2.4mm; text-align: center; }
table.info th, table.info td { font: 9pt Arial, sans-serif; } table.info td:first-child { text-align: left; } tr.tot td { font-weight: bold; }
.name { margin: 4mm 0 2mm; } .dir { font-style: italic; } .calc { margin: 0; }
.q { break-inside: avoid; margin: 0 0 4mm; } .q p { margin: 0 0 1.5mm; }
ol.ch { list-style: none; padding-left: 6mm; margin: 0; } ol.ch li { margin: .6mm 0; }
section.fr { break-before: page; } .frq { break-before: page; } section.fr h2 + .dir + .frq, section.fr h2 + .frq { break-before: avoid; }
.part { margin-top: 3mm; break-inside: avoid; } .part p { margin: 0 0 1.5mm; } .work { border: 1px solid #aaa; border-radius: 1.5mm; }
.key .part { break-inside: avoid; } .sol { background: #f3f3f3; padding: 2mm 3mm; }
table.rubric { width: 100%; } table.rubric td { text-align: left; font-size: 9.5pt; } table.rubric td.p { width: 18mm; white-space: nowrap; font-weight: bold; }
.note { font-size: 9pt; color: #333; margin: 1mm 0; } ul { margin: 0 0 1mm; padding-left: 6mm; }
`;

(async () => {
  const src = process.argv[2] || path.join(ROOT, 'data', 'model-exams', 'ap-calculus-bc-u4-test1.json');
  const e = JSON.parse(fs.readFileSync(src, 'utf8'));
  const out = path.join(ROOT, 'docs', 'model-exams', ...(e.series ? [e.series, e.label.toLowerCase().replace(/ /g, '-')] : [e.id]));
  fs.mkdirSync(out, { recursive: true });
  const cssDir = path.join(KATEX_DIR, 'dist');
  const katexCss = fs.readFileSync(path.join(cssDir, 'katex.min.css'), 'utf8');
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'model-exam-'));
  fs.cpSync(path.join(cssDir, 'fonts'), path.join(tmp, 'fonts'), { recursive: true });
  const b = await chromium.launch();
  for (const [name, body, foot] of [['student-booklet', student(e), 'Student booklet'], ['teacher-key', key(e), 'Teacher key']]) {
    const file = path.join(tmp, name + '.html');
    fs.writeFileSync(file, `<!doctype html><html><head><meta charset="utf-8"><title>${esc(e.title)}</title><style>${CSS(katexCss)}</style></head><body>${body}</body></html>`);
    const p = await b.newPage(); await p.goto('file://' + file); await p.evaluate(() => document.fonts.ready);
    await p.pdf({ path: path.join(out, name + '.pdf'), format: 'Letter', printBackground: true, displayHeaderFooter: true,
      headerTemplate: '<span></span>', footerTemplate: `<div style="font:8px Arial;width:100%;text-align:center;color:#555">${esc(e.title)} · ${foot} · page <span class="pageNumber"></span> of <span class="totalPages"></span></div>`,
      margin: { top: '16mm', bottom: '18mm', left: '16mm', right: '16mm' } });
    console.log('wrote', path.relative(ROOT, path.join(out, name + '.pdf')));
    await p.close();
  }
  await b.close(); fs.rmSync(tmp, { recursive: true, force: true });
})().catch(err => { console.error(err); process.exit(1); });
