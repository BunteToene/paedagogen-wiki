// Rendert ein Reel v2 Bild für Bild (30 fps). Aufruf: node anim.js <workdir> [nur_sekunden]
// liest <workdir>/timeline.json und <workdir>/data.json (Texte aus spec.json), schreibt <workdir>/frames/
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const WD = process.argv[2];
const tl = JSON.parse(fs.readFileSync(path.join(WD, 'timeline.json'), 'utf8'));
const D = JSON.parse(fs.readFileSync(path.join(WD, 'data.json'), 'utf8'));
const out = path.join(WD, 'frames'); fs.mkdirSync(out, { recursive: true });
const only = process.argv[3] !== undefined ? process.argv[3].split(',').map(Number) : null;
const font = fs.readFileSync(path.join(__dirname, '..', 'outfit.woff2')).toString('base64');
const C = { cream: '#FBF7EF', navy: '#1B2550', muted: '#5A6282', orange: '#F6A620', green: '#72B52B', blue: '#00A3C4', pink: '#C94B8F', red: '#D81F4C' };
const P = [C.orange, C.green, C.blue, C.pink, C.red];
const dots = `<span style="display:inline-flex;gap:8px">${P.map(c => `<span style="width:14px;height:14px;border-radius:50%;background:${c}"></span>`).join('')}</span>`;
const IC = [D.accent || C.orange];
const items = D.items.map((it, i) => [it[0], it[1], IC[0]]);
const fit = (t, a, b, c) => { const n = t.replace(/<[^>]+>/g, '').length; return n <= 18 ? a : n <= 32 ? b : c; };
const ACC = D.accent || C.orange;
// Untertitel-Markierung muss auf dem Navy-Kasten lesbar sein: dunkle Akzentfarbe -> Orange
const SUBACC = ['#1B2550', '#000000'].includes(ACC.toUpperCase()) ? C.orange : ACC.toUpperCase() === '#D81F4C' ? '#FF8FA3' : ACC; // Rot auf Navy war im Untertitel schwer lesbar (22.12.)
const PUNCH = D.hookstyle === 'punch' || process.env.HOOK === 'punch';
const HW = D.hook[0].split(/\s+/);
const HOOKTXT = ['#F6A620', '#D99100', '#E07A1F', '#F2A900'].includes(ACC.toUpperCase()) ? C.navy : '#fff';
const html = `<html><head><style>
@font-face{font-family:O;src:url(data:font/woff2;base64,${font}) format('woff2');font-weight:100 900}
*{margin:0;padding:0;box-sizing:border-box}
body{font-family:O;color:${C.navy};width:1080px;height:1920px;overflow:hidden;position:relative;background:${C.cream}}
.abs{position:absolute}
#hookbg{left:0;top:0;width:1080px;height:1920px;background:${PUNCH ? ACC : C.cream}}
#hook.p #h1,#hook.p #h2{color:${HOOKTXT}}
#hook.p .w{display:inline-block;margin:0 .12em}
#h1 .acc{color:${ACC}}
#hookline{left:390px;width:300px;height:14px;border-radius:7px;top:395px;background:${ACC}}
#brand{left:0;right:0;top:150px;display:flex;justify-content:center;align-items:center;gap:16px;font-size:36px;font-weight:500}
#hook{left:70px;right:70px;top:430px;text-align:center;transform-origin:50% 40%}
#h1{font-size:${fit(D.hook[0],150,118,92)}px;line-height:1;letter-spacing:-4px;font-weight:700}
#h2{font-size:80px;line-height:1.1;font-weight:600;margin-top:50px;letter-spacing:-1px}
#bar{left:50px;right:50px;top:225px;background:${C.navy};color:${C.cream};border-radius:30px;padding:30px 36px;text-align:center}
#bar b{display:block;font-size:60px;line-height:1.08;letter-spacing:-1px;font-weight:700;color:${C.cream}}
#bar span{display:block;font-size:44px;margin-top:10px;font-weight:500}
#mid{left:80px;right:80px;top:620px;height:600px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}
#m1{font-size:92px;line-height:1.08;letter-spacing:-2px;font-weight:600}
#m2{margin-top:50px;font-size:70px;font-weight:700;color:#fff;background:${ACC};padding:16px 44px;border-radius:999px}
.card{left:70px;right:70px;background:#fff;border-radius:28px;padding:26px 30px;display:flex;gap:28px;align-items:center;box-shadow:0 8px 30px rgba(27,37,80,.10)}
.num{flex:0 0 100px;height:100px;border-radius:50%;font-size:56px;font-weight:700;display:flex;align-items:center;justify-content:center;color:#fff}
.card small{display:block;font-size:34px;color:${C.muted};font-weight:500}
.card div.t{font-size:58px;line-height:1.12;font-weight:600;letter-spacing:-.5px}
#why{left:70px;right:70px;top:1230px;background:#fff;color:${C.navy};border-left:14px solid ${ACC};box-shadow:0 8px 30px rgba(27,37,80,.10);border-radius:28px;padding:30px 36px;font-size:54px;line-height:1.2;font-weight:600;text-align:center}
#endbg{left:0;top:0;width:1080px;height:1920px;background:${C.cream}}
#end{left:80px;right:80px;top:560px;text-align:center;color:${C.navy}}
#e1{font-size:${fit(D.end[0],118,100,84)}px;line-height:1.04;letter-spacing:-3px;font-weight:700}
#e2{font-size:56px;margin-top:60px;font-weight:600;color:#fff;background:${ACC};display:inline-block;padding:16px 40px;border-radius:999px}
#stage{left:0;top:0;width:1080px;height:1920px;transform-origin:50% 45%}
#sub #subt .hl{color:${SUBACC};padding:0;background:none;border-radius:0;font-size:inherit}
#sub{left:0;right:0;top:1440px;display:flex;justify-content:center}
#sub span{background:${C.navy};color:#fff;font-size:66px;font-weight:700;padding:14px 34px;border-radius:20px;letter-spacing:-.5px;box-shadow:0 0 0 4px rgba(251,247,239,.85)}
#sub span.wd{display:inline-block;background:none;box-shadow:none;padding:0 .2em;font-size:inherit;border-radius:0;transform-origin:50% 80%}
#sub #subt{display:inline-block}
#prog{left:0;bottom:0;height:12px;width:1080px;background:${ACC};transform-origin:0 50%}
</style></head><body>
<div id="hookbg" class="abs"></div><div id="endbg" class="abs"></div><div id="stage" class="abs"><div id="hookline" class="abs"></div>
<div id="brand" class="abs">${dots}<span>Pädagogik-Wiki</span></div>
<div id="hook" class="abs${PUNCH ? ' p' : ''}"><div id="h1">${PUNCH ? HW.map((w, i) => `<span class="w" id="w${i}">${w}</span>`).join('') : D.hook[0]}</div><div id="h2">${D.hook[1]}</div></div>
<div id="bar" class="abs"><b id="bart">${D.bar[0]}</b><span>${D.bar[1]}</span></div>
<div id="mid" class="abs"><div id="m1">${D.promise[0]}</div><div id="m2">${D.promise[1]}</div></div>
${items.map((it, i) => `<div class="card abs" id="c${i}" style="top:${510 + i * 230}px"><div class="num" id="n${i}" style="background:${it[2]}">${i + 1}</div><div><small>${it[1]}</small><div class="t">${it[0]}</div></div></div>`).join('')}
<div id="why" class="abs">${D.why}</div>
<div id="end" class="abs"><div id="e1">${D.end[0]}</div><div id="e2">${D.end[1]}</div></div>
</div><div id="sub" class="abs"><span id="subt"></span></div><div id="prog" class="abs"></div>
</body></html>`;

const S = tl.starts;
// Hilfsfunktionen
const clamp = x => Math.max(0, Math.min(1, x));
const ease = x => 1 - Math.pow(1 - clamp(x), 3);
const pop = (t, t0, d = 0.28) => { const x = clamp((t - t0) / d); return x <= 0 ? 0 : 1 + 0.10 * Math.sin(Math.PI * x) * (1 - x) ; };

// Bewegungskurven (11.12.): GSAP (kostenlos, npm i -g gsap), sonst gleichwertige eigene Formeln
let G;
try { const g = require('gsap'); const gs = g.gsap || g; G = { back: gs.parseEase('back.out(1.8)'), el: gs.parseEase('elastic.out(1, 0.45)') }; }
catch (e) { const c1 = 1.8, c3 = c1 + 1, c4 = 2 * Math.PI / (0.45 / 1);
  G = { back: x => 1 + c3 * Math.pow(x - 1, 3) + c1 * Math.pow(x - 1, 2),
        el: x => x <= 0 ? 0 : x >= 1 ? 1 : 1 + Math.pow(2, -10 * x) * Math.sin((x - 0.45 / 4) * c4) };
  console.error('Hinweis: gsap nicht gefunden, nutze eigene Kurven'); }
function state(t) {
  const st = {};
  const inHook = t < S[1] - 0.15, inEnd = t >= S[6] - 0.15;
  const tr = ease((t - (S[1] - 0.15)) / 0.3);         // Übergang Hook -> Inhalt
  const te = ease((t - (S[6] - 0.15)) / 0.3);         // Übergang -> Schluss
  st.hookbg = { opacity: 1 - tr };
  st.hookline = { opacity: 1 - tr, transform: `scaleX(${ease(t / 0.4)})` };
  st.endbg = { opacity: te };
  st.brand = { color: C.navy };
  // Hook: ab Bild 1 sichtbar, leichter Zoom; Zeile 2 erscheint zur gesprochenen Stelle
  const z = PUNCH ? 1.14 - 0.14 * ease(t / 0.22) + 0.04 * clamp(t / 3) : 0.94 + 0.06 * ease(t / 0.35) + 0.03 * clamp(t / 4);
  if (PUNCH) {
    // Hook-Wörter knallen nacheinander rein (erstes Wort schon im ersten Bild), leichter Wackler
    HW.forEach((w, i) => { const t0 = i * 0.1; const a = i === 0 ? 1 : clamp((t - t0) / 0.08);
      st['w' + i] = { opacity: a, transform: `scale(${i === 0 ? 1 : (pop(t, t0, 0.3) || 0.6)}) translateY(${(1 - a) * 40}px)` }; });
    const sh = t < 0.5 ? Math.sin(t * 60) * 6 * (1 - t / 0.5) : 0;
    st.hookline = { opacity: 0 };
    st.brand = { color: HOOKTXT === '#fff' && t < S[1] - 0.15 ? '#fff' : C.navy };
    st.hook = { opacity: 1 - tr, transform: `translateX(${sh.toFixed(1)}px) scale(${z})` };
  }
  if (!PUNCH) st.hook = { opacity: 1 - tr, transform: `scale(${z})` };
  st.h2 = { opacity: ease((t - tl.hook2 + 0.05) / 0.25), transform: `translateY(${30 * (1 - ease((t - tl.hook2 + 0.05) / 0.25))}px)` };
  // feste Überschrift oben ab Inhaltsteil
  st.bar = { opacity: tr * (1 - te), transform: `translateY(${-40 * (1 - tr)}px)` };
  // Mitte: "Sag lieber" + "So geht's" (Pille poppt)
  const midOut = ease((t - (S[2] - 0.2)) / 0.25);
  st.mid = { opacity: tr * (1 - midOut) };
  const sg = tl.promise_pop;
  st.m2 = { opacity: clamp((t - sg + 0.05) / 0.12), transform: `scale(${Math.max(0.001, G.el(clamp((t - sg + 0.05) / 0.6)))})` };
  // Karten nacheinander von rechts
  for (let i = 0; i < 3; i++) {
    const a = ease((t - (S[2 + i] - 0.1)) / 0.35);
    const dim = i < 2 ? 0 : 0;
    const b = G.back(clamp((t - (S[2 + i] - 0.1)) / 0.45));
    st['c' + i] = { opacity: clamp((t - (S[2 + i] - 0.1)) / 0.15) * (1 - te), transform: `translateX(${(1 - b) * 340}px) rotate(${(1 - b) * 4}deg)` };
    const n = G.el(clamp((t - (S[2 + i] + 0.05)) / 0.7));
    st['n' + i] = { transform: `scale(${n}) rotate(${(1 - n) * -40}deg)` };
  }
  const w = ease((t - (S[5] - 0.1)) / 0.3);
  st.why = { opacity: w * (1 - te), transform: `translateY(${(1 - w) * 60}px)` };
  st.end = { opacity: te, transform: `scale(${0.94 + 0.06 * te + 0.02 * clamp((t - S[6]) / 4)})` };
  const e2 = ease((t - (S[6] + tl.lens[6] + 0.1)) / 0.3);
  const e2b = G.el(clamp((t - (S[6] + tl.lens[6] + 0.1)) / 0.7)); st.e2 = { opacity: e2, transform: `scale(${Math.max(0.001, e2b)})` };
  const s = tl.subs.find(s => t >= s.a - 0.04 && t < s.e);
  st.sub = { opacity: s ? 1 : 0, top: inEnd ? '1300px' : '1480px' };
  st.subt = { background: C.navy, color: '#fff' };
  st.subtText = s ? s.t : '';
  st.subtW = s && s.w ? s.w.map(([w, a, e]) => { const on = t >= a - 0.03; const k = G.back(clamp((t - a + 0.03) / 0.22));
     const cur = t >= a - 0.03 && t < e + 0.05; return { w, o: on ? 1 : 0.55, s: cur ? 1 + (w.length > 8 ? 0.03 : 0.1) * Math.sin(Math.PI * clamp((t - a + 0.03) / 0.3)) + (w.length > 8 ? 0.015 : 0.04) : 1, c: cur ? SUBACC : '#fff' }; }) : null;
  st.subtHl = s && s.hl ? s.hl : '';
  // Überschrift oben tippt sich beim ersten Erscheinen Buchstabe für Buchstabe ein
  const full = D.bar[0], tw = clamp((t - (S[1] - 0.1)) / Math.min(0.9, 0.035 * full.length));
  st.barText = full.slice(0, Math.max(1, Math.round(full.length * tw)));
  // sanfter Dauer-Zoom je Abschnitt + kleiner Ruck beim Abschnittswechsel (nicht im Hook/Schluss)
  let k = 0; for (let i = 1; i < 6; i++) if (t >= S[i] - 0.1) k = i;
  const since = t - (S[k] - 0.1);
  const zoom = (inHook || inEnd) ? 1 : 1 + 0.012 * clamp(since / 3) + 0.012 * Math.sin(Math.PI * clamp(since / 0.35)) * (k > 1 ? 1 : 0);
  st.prog = { transform: `scaleX(${(t / tl.total).toFixed(4)})`, opacity: inHook ? 0 : 1 };
  st.stage = { transform: `scale(${zoom.toFixed(4)})` };
  return st;
}

(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.setContent(html); await p.evaluate(() => document.fonts.ready);
  // Kästen 1–3 und Merksatz untereinander stapeln: nie überlappen (Person 07.12.), Untertitel ab 1440 px frei lassen
  const lay = await p.evaluate(() => {
    const cards = [...document.querySelectorAll('.card')], why = document.getElementById('why');
    for (const fs of [58, 54, 50, 46]) {
      cards.forEach(c => { c.querySelector('.t').style.fontSize = fs + 'px'; });
      let y = 510; const tops = [];
      cards.forEach(c => { c.style.top = y + 'px'; tops.push([y, c.offsetHeight]); y += c.offsetHeight + 26; });
      why.style.top = (y + 14) + 'px'; const bottom = y + 14 + why.offsetHeight;
      if (bottom <= 1425) return { fs, tops, why: [y + 14, why.offsetHeight], bottom };
    }
    return null;
  });
  if (!lay) throw new Error('Kästen passen nicht ohne Überlappung: Texte kürzen');
  console.error('Layout Kästen', JSON.stringify(lay));
  if (process.env.LAYOUT_ONLY) { console.log(JSON.stringify(lay)); await b.close(); return; }
  const N = Math.round(tl.total * 30);
  const frames = only ? only.map(s => Math.round(s * 30)) : [...Array(N).keys()];
  for (const f of frames) {
    const st = state(f / 30);
    await p.evaluate((st) => {
      for (const [id, css] of Object.entries(st)) {
        if (id === 'subtHl' || id === 'subtW') continue;
        if (id === 'subtText') {
          const el = document.getElementById('subt'); el.textContent = css;
          if (st.subtW) el.innerHTML = st.subtW.map(x => `<span class="wd" style="opacity:${x.o};transform:scale(${x.s.toFixed(3)});color:${x.c}">${x.w}</span>`).join('');
          else if (st.subtHl) el.innerHTML = el.innerHTML.replace(st.subtHl, '<span class="hl">' + st.subtHl + '</span>');
          continue; }
        if (id === 'barText') { document.getElementById('bart').textContent = css; continue; }
        Object.assign(document.getElementById(id).style, Object.fromEntries(Object.entries(css).map(([k, v]) => [k, String(v)])));
      }
    }, st);
    await p.screenshot({ path: path.join(out, `f${String(f).padStart(5, '0')}.jpg`), type: 'jpeg', quality: 90 });
  }
  await b.close();
})();
