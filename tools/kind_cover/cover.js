// Cover/Vorschaubild mit gezeichnetem Kind (Person 16.12.2026: Variante A Kinderbuch mit Teddy).
// node tools/kind_cover/cover.js spec.json   spec = [{out, text, acc, kid:{style,hair,skin,skinSh,mood,teddy,pyjama,top,top2}}]
// Haarfarbe muss sich vom Akzent-Kreis abheben (blond nicht auf Orange).
// text: Wörter in GROSSBUCHSTABEN bekommen die Akzentfarbe. Sauberer einfarbiger Hintergrund (Regel 14.12.).
const fs=require('fs'),path=require('path');const {child}=require('./book.js');const {chromium}=require('playwright');
const FONT=path.resolve(__dirname,'../outfit.woff2');
const esc=s=>s.replace(/&/g,'&amp;').replace(/</g,'&lt;');
(async()=>{const spec=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const c of spec){
 let acc=c.acc||'#F5A623';
 const hex=acc.replace('#','');if(parseInt(hex.slice(0,2),16)+parseInt(hex.slice(2,4),16)+parseInt(hex.slice(4,6),16)<250)acc='#F5A623';
 const words=c.text.split(/\s+/).map(w=>/[A-ZÄÖÜ]{2,}/.test(w)&&w===w.toUpperCase()?`<b>${esc(w)}</b>`:esc(w)).join(' ');
 const n=c.text.length, fs_=n<=22?150:n<=30?136:n<=40?120:104;
 const art=child(c.kid||{}).replace('<svg ','<svg style="width:900px;height:1080px;display:block" ');
 const html=`<html><head><style>@font-face{font-family:O;src:url(file://${FONT})}body{margin:0;width:1080px;height:1920px;background:#1B264F;font-family:O;font-weight:700;color:#fff;position:relative;overflow:hidden}
 .brand{position:absolute;top:150px;width:100%;text-align:center;font-size:46px}.q{position:absolute;top:330px;left:60px;right:60px;height:640px;display:flex;align-items:center;justify-content:center;text-align:center;font-size:${fs_}px;line-height:1.1}.q b{color:${acc}}
 .disc{position:absolute;left:90px;top:1010px;width:900px;height:900px;border-radius:50%;background:${acc};opacity:.9}.art{position:absolute;left:90px;bottom:-50px}</style></head><body>
 <div class=brand>${esc(c.brand||'Pädagogik-Wiki')}</div><div class=q><div>${words}</div></div><div class=disc></div><div class=art>${art}</div></body></html>`;
 const tmp=path.join(require('os').tmpdir(),'kind_cover.html');fs.writeFileSync(tmp,html);
 await p.goto('file://'+tmp);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(200);
 let over=true;for(let fz=fs_;fz>=84;fz-=6){over=await p.evaluate(fz=>{const q=document.querySelector('.q');q.style.fontSize=fz+'px';const d=q.firstElementChild;return d.scrollWidth>960||[...d.querySelectorAll('b')].some(b=>b.getBoundingClientRect().width>960)||d.getBoundingClientRect().height>640},fz);if(!over)break;}
 if(over)throw new Error('Text zu groß: '+c.text);
 await p.screenshot({path:c.out,type:'jpeg',quality:92});console.log('ok',c.out);}
await b.close();})().catch(e=>{console.error(e.message);process.exit(1)});
