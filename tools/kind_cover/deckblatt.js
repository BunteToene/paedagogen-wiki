// Playlist-Deckblatt 16:9 (Person 18.12.2026): großer Playlist-Name, gezeichnetes Kind mit Teddy, sauberer Hintergrund.
// node tools/kind_cover/deckblatt.js spec.json   spec = [{out, title, sub, acc, kid}]
const fs=require('fs'),path=require('path');const {child}=require('./book.js');const {chromium}=require('playwright');
const FONT=path.resolve(__dirname,'../outfit.woff2');
const esc=s=>s.replace(/&/g,'&amp;').replace(/</g,'&lt;');
(async()=>{const spec=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});
for(const c of spec){
 const acc=c.acc||'#F5A623';
 const words=esc(c.title).replace(/[A-ZÄÖÜ]{2,}(?:-[A-ZÄÖÜ]{2,})*-?\??/g,m=>`<b>${m}</b>`);
 const art=child(c.kid||{}).replace('<svg ','<svg style="width:640px;height:768px;display:block" ');
 const html=`<html><head><style>@font-face{font-family:O;src:url(file://${FONT})}body{margin:0;width:1920px;height:1080px;background:#1B264F;font-family:O;font-weight:700;color:#fff;position:relative;overflow:hidden}
 .brand{position:absolute;top:110px;left:120px;font-size:52px;opacity:.9}.t{position:absolute;top:220px;left:120px;width:1020px;height:520px;display:flex;align-items:center;font-size:170px;line-height:1.02}.t b{color:${acc}}
 .sub{position:absolute;left:120px;top:800px;width:1000px;font-size:54px;line-height:1.2;color:#DDE3F5}
 .disc{position:absolute;left:1230px;top:300px;width:620px;height:620px;border-radius:50%;background:${acc};opacity:.9}.art{position:absolute;left:1220px;bottom:-60px}</style></head><body>
 <div class=brand>Pädagogen-Wiki · Playlist</div><div class=t><div>${words}</div></div><div class=sub>${esc(c.sub)}</div><div class=disc></div><div class=art>${art}</div></body></html>`;
 const tmp=path.join(require('os').tmpdir(),'deckblatt.html');fs.writeFileSync(tmp,html);
 await p.goto('file://'+tmp);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(200);
 for(let fz=170;fz>=90;fz-=6){const over=await p.evaluate(fz=>{const q=document.querySelector('.t');q.style.fontSize=fz+'px';const d=q.firstElementChild;return d.scrollWidth>1020||d.getBoundingClientRect().height>520},fz);if(!over)break;}
 await p.screenshot({path:c.out,type:'jpeg',quality:92});console.log('ok',c.out);}
await b.close();})().catch(e=>{console.error(e.message);process.exit(1)});
