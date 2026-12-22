// Cover mit Szene statt Porträt (Person 22.12.2026: feste Regel für alle Plattformen, ab Post 23.12.2026).
// node tools/kind_cover/szene.js <szenen-datei.js> <ausgabeordner> [schlüssel,schlüssel]
// Szenen-Datei: module.exports={ '<post-ordner>': {text, acc, back:'<svg im Kreis>', art:()=>'<svg Figuren>'} } mit Teilen aus figuren.js.
const fs=require('fs'),path=require('path'),os=require('os');const {chromium}=require('playwright');
const S=require(path.resolve(process.argv[2])),OUT=path.resolve(process.argv[3]),nur=process.argv[4]?process.argv[4].split(','):Object.keys(S);
const FONT=path.resolve(__dirname,'../outfit.woff2'),NAVY='#1B264F',LC=['#F6A620','#72B52B','#00A3C4','#C94B8F'];
const blk=sz=>'WIKI'.split('').map((l,i)=>`<span style="display:inline-flex;width:${sz}px;height:${sz}px;border-radius:${sz*0.19}px;background:${LC[i]};transform:rotate(${[-6,4,-3,6][i]}deg);align-items:center;justify-content:center;font-size:${sz*0.8}px;color:${i==3?'#fff':'#1B2550'};margin:0 ${sz*0.06}px;box-shadow:0 ${sz*0.05}px 0 rgba(0,0,0,.25)">${l}</span>`).join('');
const logo=`<div style="position:absolute;top:266px;width:100%;text-align:center"><div style="font-size:84px;line-height:1;letter-spacing:-2px">Pädagogik</div><div style="margin-top:14px;display:flex;justify-content:center">${blk(80)}</div></div>`;
const rgb=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16)),lum=h=>{const [r,g,b]=rgb(h).map(v=>(v/=255)<=.03928?v/12.92:((v+.055)/1.055)**2.4);return .2126*r+.7152*g+.0722*b};
const kontrast=(a,b)=>{const x=lum(a)+.05,y=lum(b)+.05;return Math.max(x,y)/Math.min(x,y)};
const heller=h=>{let c=h;while(kontrast(c,NAVY)<3.2)c='#'+rgb(c).map(v=>Math.round(v+(255-v)*.08).toString(16).padStart(2,'0')).join('');return c};
(async()=>{const b=await chromium.launch();fs.mkdirSync(OUT,{recursive:true});
await Promise.all(nur.map(async k=>{const c=S[k];if(!c)throw Error('Szene fehlt: '+k);const p=await b.newPage({viewport:{width:1080,height:1920}});
 let acc=c.acc;if(rgb(acc).reduce((a,v)=>a+v)<250)acc='#F5A623';
 const esc=s=>s.replace(/&/g,'&amp;').replace(/</g,'&lt;');
 const words=c.text.split(/\s+/).map(w=>/[A-ZÄÖÜ]{2,}/.test(w)&&w===w.toUpperCase()?`<b>${esc(w)}</b>`:esc(w)).join(' ');const n=c.text.length,f0=n<=22?150:n<=30?136:n<=40?120:104;
 const tmp=path.join(fs.mkdtempSync(path.join(os.tmpdir(),'szene-')),'s.html');
 fs.writeFileSync(tmp,`<meta charset=utf8><style>@font-face{font-family:O;src:url(file://${FONT})}body{margin:0;width:1080px;height:1920px;background:${NAVY};font-family:O;font-weight:700;color:#fff;position:relative;overflow:hidden}.q{position:absolute;top:480px;left:60px;right:60px;height:460px;display:flex;align-items:center;justify-content:center;text-align:center;line-height:1.1}.q b{color:${heller(acc)}}svg{position:absolute;left:0;top:1010px;overflow:visible}</style>${logo}<div class=q><div>${words}</div></div>
 <svg width=1080 height=910 viewBox="0 0 1080 910"><clipPath id=dc><circle cx=540 cy=450 r=450 /></clipPath><circle cx=540 cy=450 r=450 fill="${acc}" opacity=.9 /><g clip-path="url(#dc)">${c.back||''}</g>${c.art()}</svg>`);
 await p.goto('file://'+tmp);await p.evaluate(()=>document.fonts.ready);
 let ok=false;for(let z=f0;z>=84;z-=6){ok=await p.evaluate(z=>{const q=document.querySelector('.q');q.style.fontSize=z+'px';const d=q.firstElementChild;return d.scrollWidth<=960&&[...d.querySelectorAll('b')].every(b=>b.getBoundingClientRect().width<=960)&&d.getBoundingClientRect().height<=450},z);if(ok)break;}
 if(!ok)throw Error('Text zu groß: '+k);await p.screenshot({path:path.join(OUT,k+'.jpg'),type:'jpeg',quality:92});console.log('ok',k);await p.close();}));
await b.close();})().catch(e=>{console.error(e.message);process.exit(1)});
