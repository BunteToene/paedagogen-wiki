// Playlist-Deckblatt 16:9 im Stil des neuen Logos (Person 21.12.2026: „ähnlich wie unser neues Logo“).
// Creme-Hintergrund, Farbstreifen, Wort in bunten Bauklötzen wie WIKI im Logo, gezeichnetes Kind mit Teddy.
// node tools/kind_cover/deckblatt2.js spec.json   spec = [{out, line, blocks, sub, bg, kid}]
const fs=require('fs'),path=require('path');const {child}=require('./book.js');const {chromium}=require('playwright');
const FONT=path.resolve(__dirname,'../outfit.woff2');
const N='#1B2550',C='#FAF5EC',MUTED='#4E5678',COL=['#F6A620','#72B52B','#00A3C4','#C94B8F','#D81F4C'];
const esc=s=>s.replace(/&/g,'&amp;').replace(/</g,'&lt;');
const blocks=(w,s,off=0)=>`<div style="display:flex;gap:${s*0.12}px">${[...w].map((l,i)=>{const c=COL[(i+off)%5];return `<div style="width:${s}px;height:${s}px;border-radius:${s*0.19}px;background:${c};transform:rotate(${[-5,4,-3,5,-4,3,-2][i%7]}deg);display:flex;align-items:center;justify-content:center;font-size:${s*0.74}px;font-weight:700;color:${(c=='#C94B8F'||c=='#D81F4C')?'#fff':N};box-shadow:0 ${s*0.05}px 0 rgba(27,37,80,.18)">${esc(l)}</div>`}).join('')}</div>`;
const stripe=`<div style="position:absolute;left:0;right:0;top:0;height:16px;display:flex">${COL.map(c=>`<div style="flex:1;background:${c}"></div>`).join('')}</div>`;
(async()=>{const spec=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});
for(const c of spec){
 const art=child(c.kid||{}).replace('<svg ','<svg style="width:600px;height:720px;display:block" ');
 const bs=Math.min(140,Math.floor(1000/(c.blocks.length*1.12)));
 const html=`<html><head><style>@font-face{font-family:O;src:url(file://${FONT})}body{margin:0;width:1920px;height:1080px;background:${C};font-family:O;font-weight:700;color:${N};position:relative;overflow:hidden}</style></head><body>
 ${stripe}
 <div style="position:absolute;left:-160px;top:-260px;width:620px;height:620px;border-radius:50%;background:#FBE9D0"></div>
 <div style="position:absolute;left:120px;top:96px;display:flex;align-items:center;gap:18px;font-size:46px">Pädagogik ${blocks('WIKI',52)}<span style="font-weight:500;color:${MUTED};margin-left:10px">· Playlist</span></div>
 <div style="position:absolute;left:120px;top:280px;width:1060px">
  ${c.line?`<div style="font-size:150px;line-height:1;letter-spacing:-2px;margin-bottom:34px">${esc(c.line)}</div>`:''}
  ${blocks(c.blocks,bs,c.off||0)}
  <div style="font-size:52px;font-weight:500;line-height:1.25;color:${MUTED};margin-top:56px;width:980px">${esc(c.sub)}</div>
 </div>
 <div style="position:absolute;left:1240px;top:300px;width:600px;height:600px;border-radius:50%;background:${c.bg||'#FDE3B5'}"></div>
 <div style="position:absolute;left:1240px;bottom:-60px">${art}</div>
 <div style="position:absolute;right:-140px;top:-170px;width:400px;height:400px;border-radius:50%;border:9px solid #BFE3EA"></div>
 </body></html>`;
 const tmp=path.join(path.dirname(path.resolve(c.out)),'.deck.html');fs.writeFileSync(tmp,html);
 await p.goto('file://'+tmp);await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:c.out,type:'jpeg',quality:92});fs.unlinkSync(tmp);console.log('ok',c.out);}
await b.close();})();
