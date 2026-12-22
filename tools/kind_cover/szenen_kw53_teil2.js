// Szenen-Cover 01.01. bis 04.01.2027 und 2 Karussell-Titel (Entscheidung Person 22.12.2026: Szene statt Porträt). Eigene Zeichnung.
// NODE_PATH=$(npm root -g) node tools/kind_cover/szenen_kw53_teil2.js <repo> <ausgabeordner> [Filter]
const fs=require('fs'),path=require('path');const {chromium}=require('playwright');
const REPO=path.resolve(process.argv[2]),OUT=path.resolve(process.argv[3]);
const FONT=path.join(REPO,'tools/outfit.woff2'),NAVY='#1B264F';
const LC=['#F6A620','#72B52B','#00A3C4','#C94B8F'];
const blk=sz=>'WIKI'.split('').map((l,i)=>`<span style="display:inline-flex;width:${sz}px;height:${sz}px;border-radius:${sz*0.19}px;background:${LC[i]};transform:rotate(${[-6,4,-3,6][i]}deg);align-items:center;justify-content:center;font-size:${sz*0.8}px;color:${i==3?'#fff':'#1B2550'};margin:0 ${sz*0.06}px;box-shadow:0 ${sz*0.05}px 0 rgba(0,0,0,.25)">${l}</span>`).join('');
const logo=`<div style="position:absolute;top:266px;width:100%;text-align:center"><div style="font-size:84px;line-height:1;letter-spacing:-2px">Pädagogik</div><div style="margin-top:14px;display:flex;justify-content:center">${blk(80)}</div></div>`;
// Kopf wie in book.js (Mitte 300/295, Radius ca. 150), mit mehr Gesichtsausdrücken und Blickrichtung
function head(o){const {skin,sh,hair}=o,g=o.gaze||0,gy=o.gazeY||0,M='#8A3B32';
 const S=(d,w=7)=>`<path d="${d}" stroke="${M}" stroke-width="${w}" fill="none" stroke-linecap="round"/>`;
 const brow={happy:'M222 258 Q245 246 266 254M334 254 Q355 246 378 258',doubt:'M222 266 Q245 250 268 250M332 250 Q355 250 378 266',angry:'M220 246 Q246 250 270 268M330 268 Q354 250 380 246',cry:'M218 268 Q244 256 268 246M332 246 Q356 256 382 268',sing:'M222 252 Q245 238 266 248M334 248 Q355 238 378 252',sleepy:'M222 262 Q245 254 268 262M332 262 Q355 254 378 262',look:'M222 256 Q245 248 266 256M334 256 Q355 248 378 256'}[o.mood];
 const mouth={sing:`<ellipse cx="300" cy="378" rx="26" ry="30" fill="${M}"/><ellipse cx="300" cy="394" rx="16" ry="10" fill="#E98B8B"/>`,sleepy:`<ellipse cx="300" cy="374" rx="20" ry="24" fill="${M}"/>`,look:S('M280 366 Q300 380 320 366'),happy:`<path d="M268 358 Q300 398 332 358 Z" fill="${M}"/><path d="M284 377 Q300 388 316 377" fill="#E98B8B"/>`,doubt:S('M280 374 Q292 364 304 371 Q314 377 324 368'),angry:`<path d="M272 380 Q300 346 328 380 Q300 372 272 380Z" fill="${M}" stroke="${M}" stroke-width="6" stroke-linejoin="round"/>`,cry:`<path d="M252 372 Q252 336 300 336 Q348 336 348 372 Q348 420 300 420 Q252 420 252 372Z" fill="${M}"/><path d="M270 404 Q300 380 330 404 Q318 418 300 418 Q282 418 270 404Z" fill="#E98B8B"/><path d="M272 343 Q300 336 328 343 L326 352 Q300 347 274 352Z" fill="#fff"/>`}[o.mood];
 const eyes=o.mood==='cry'?`<g stroke="#2E2A3A" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="M224 292 L256 306 L226 318"/><path d="M376 292 L344 306 L374 318"/></g>`
  :o.mood==='sleepy'?`<g stroke="#2E2A3A" stroke-width="9" fill="none" stroke-linecap="round"><path d="M226 306 Q245 320 264 306"/><path d="M336 306 Q355 320 374 306"/></g>`
  :[245,355].map(x=>`<ellipse cx="${x+g}" cy="${305+gy}" rx="15" ry="19" fill="#2E2A3A"/><circle cx="${x+g+5}" cy="${298+gy}" r="5.5" fill="#fff"/>`).join('');
 const tears=o.tears?`<g fill="#8FD3F4"><path d="M196 326 q-16 26 0 36 q16 -10 0 -36Z"/><path d="M404 326 q16 26 0 36 q-16 -10 0 -36Z"/><path d="M178 376 q-13 22 0 30 q13 -8 0 -30Z"/><path d="M422 376 q13 22 0 30 q-13 -8 0 -30Z"/></g>`:'';
 const pig=o.style==='pigtails'?`<ellipse cx="130" cy="330" rx="42" ry="70" fill="${hair}" transform="rotate(20 130 330)"/><ellipse cx="470" cy="330" rx="42" ry="70" fill="${hair}" transform="rotate(-20 470 330)"/><circle cx="160" cy="275" r="14" fill="#E8607A"/><circle cx="440" cy="275" r="14" fill="#E8607A"/>`:'';
 const curl=o.style==='curly'?`<g fill="${hair}">${[[175,200],[215,160],[265,140],[320,140],[370,160],[410,200],[430,250],[165,250]].map(([x,y])=>`<circle cx="${x}" cy="${y}" r="52"/>`).join('')}</g>`:'';
 const oma=o.style==='oma'?`<circle cx="300" cy="118" r="66" fill="${hair}"/><path d="M262 96 Q300 70 338 96M256 122 Q300 98 344 122" stroke="${o.hair2}" stroke-width="7" fill="none" stroke-linecap="round"/><ellipse cx="300" cy="268" rx="172" ry="150" fill="${hair}"/>`:'';
 const fringe=o.style==='curly'?'':o.style==='oma'?`<path d="M146 300 Q140 140 300 138 Q460 140 454 300 Q440 226 372 200 Q320 184 300 206 Q280 184 228 200 Q160 226 146 300Z" fill="${hair}"/>`
  :`<path d="M150 285 Q150 150 300 140 Q450 150 450 285 Q430 225 380 215 Q350 245 300 232 Q250 248 225 215 Q170 225 150 285 Z" fill="${hair}"/>`;
 const glasses=o.style==='oma'?`<g stroke="#4A5AA8" stroke-width="8" fill="#ffffff" fill-opacity=".18"><circle cx="243" cy="305" r="42"/><circle cx="357" cy="305" r="42"/><path d="M285 300 Q300 290 315 300" fill="none"/></g>`:'';
 return `${pig}${curl}${oma}<ellipse cx="152" cy="305" rx="26" ry="32" fill="${sh}"/><ellipse cx="448" cy="305" rx="26" ry="32" fill="${sh}"/><ellipse cx="300" cy="295" rx="152" ry="150" fill="${skin}"/>${fringe}
 <path d="${brow}" stroke="${o.browC||hair}" stroke-width="${o.mood==='angry'?11:9}" fill="none" stroke-linecap="round"/>
 <ellipse cx="205" cy="350" rx="28" ry="17" fill="#F08A8A" opacity="${o.mood==='cry'||o.mood==='angry'?.8:.45}"/><ellipse cx="395" cy="350" rx="28" ry="17" fill="#F08A8A" opacity="${o.mood==='cry'||o.mood==='angry'?.8:.45}"/>
 ${eyes}<path d="M${292+g/2} ${o.mood==='cry'?320:335} q8 8 16 0" stroke="${sh}" stroke-width="6" fill="none" stroke-linecap="round"/>${mouth}${glasses}${tears}`;}
const at=(x,y,s,r,inner)=>`<g transform="translate(${x} ${y}) rotate(${r}) scale(${s}) translate(-300 -295)">${inner}</g>`; // x/y = Kopfmitte
const teddyHead=`<circle cx="-58" cy="-78" r="26" fill="#A8693F"/><circle cx="58" cy="-78" r="26" fill="#A8693F"/><circle cx="-58" cy="-78" r="13" fill="#D9A273"/><circle cx="58" cy="-78" r="13" fill="#D9A273"/><ellipse cx="0" cy="-30" rx="72" ry="62" fill="#B97A4B"/><ellipse cx="0" cy="-10" rx="30" ry="22" fill="#E2B184"/><circle cx="-26" cy="-42" r="7" fill="#3A2416"/><circle cx="26" cy="-42" r="7" fill="#3A2416"/><ellipse cx="0" cy="-18" rx="9" ry="6" fill="#3A2416"/>`;
const teddy=(x,y,s,r,arms)=>`<g transform="translate(${x} ${y}) rotate(${r}) scale(${s})"><g fill="#A8693F"><ellipse cx="-50" cy="146" rx="30" ry="36"/><ellipse cx="50" cy="146" rx="30" ry="36"/></g><path d="${arms||'M-55 50 L-100 90M55 50 L100 90'}" stroke="#A8693F" stroke-width="46" stroke-linecap="round" fill="none"/><ellipse cx="0" cy="80" rx="74" ry="74" fill="#B97A4B"/><ellipse cx="0" cy="88" rx="44" ry="46" fill="#D9A273"/>${teddyHead}</g>`;
const arm=(d,c,w=64)=>`<path d="${d}" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round" fill="none"/>`;
const hand=(x,y,c,rx=36,ry=32,r=0)=>`<ellipse cx="${x}" cy="${y}" rx="${rx}" ry="${ry}" fill="${c}" transform="rotate(${r} ${x} ${y})"/>`;
let uid=0;
const torso=(x,y,w,h,c,c2,r=0)=>{const id='t'+(++uid);const d=`M${-w/2} ${h} L${-w/2+8} 130 Q${-w/2+14} 18 -52 4 Q0 -8 52 4 Q${w/2-14} 18 ${w/2-8} 130 L${w/2} ${h} Z`;return `<g transform="translate(${x} ${y}) rotate(${r})"><clipPath id="${id}"><path d="${d}"/></clipPath><path d="${d}" fill="${c}"/><g clip-path="url(#${id})" stroke="${c2}" stroke-width="16" opacity=".8">${Array.from({length:Math.ceil(h/58)},(_,i)=>`<path d="M${-w} ${90+i*58} H${w}"/>`).join('')}</g></g>`;};
const neck=(x,y,sh)=>`<rect x="${x-34}" y="${y-20}" width="68" height="84" rx="30" fill="${sh}"/>`;
const L={skin:'#F4C9A8',sh:'#E3AE8C'},D={skin:'#A8714A',sh:'#8E5B39'};
const M1={skin:'#E0AE82',sh:'#C8915F'},N={skin:'#8A5637',sh:'#704329'};
const kids={};
const body=(x,y,c,c2,p,r=0,w=300,h=480)=>torso(x,y+140,w,h,c,c2,r)+neck(x,y+112,p.sh); // Kind: x/y = Kopfmitte, Kopf mit at(x,y,.93,...)
const note=(x,y,s=1,r=0,c='#fff')=>`<g transform="translate(${x} ${y}) rotate(${r}) scale(${s})" fill="${c}"><ellipse cx="0" cy="0" rx="22" ry="17" transform="rotate(-20)"/><rect x="13" y="-88" width="10" height="86" rx="4"/><path d="M13 -88 Q48 -76 46 -36 Q36 -62 13 -58Z"/></g>`;
const note2=(x,y,s=1,r=0,c='#fff')=>`<g transform="translate(${x} ${y}) rotate(${r}) scale(${s})" fill="${c}"><ellipse cx="0" cy="0" rx="20" ry="16" transform="rotate(-20)"/><ellipse cx="74" cy="-12" rx="20" ry="16" transform="rotate(-20 74 -12)"/><rect x="11" y="-88" width="10" height="86"/><rect x="85" y="-100" width="10" height="86"/><path d="M11 -92 L95 -106 V-82 L11 -68Z"/></g>`;
const star=(x,y,r,c='#fff')=>{let d='';for(let i=0;i<10;i++){const q=i%2?r*.45:r,a=-Math.PI/2+i*Math.PI/5;d+=(i?'L':'M')+(x+q*Math.cos(a)).toFixed(1)+' '+(y+q*Math.sin(a)).toFixed(1);}return `<path d="${d}Z" fill="${c}" stroke="${c}" stroke-width="${r*.18}" stroke-linejoin="round"/>`;};
const clock=(x,y,r,h,m,op=1)=>`<g opacity="${op}"><circle cx="${x}" cy="${y}" r="${r}" fill="#fff"/><circle cx="${x}" cy="${y}" r="${r}" fill="none" stroke="#1B264F" stroke-width="${r*.13}"/>${[0,3,6,9].map(i=>`<circle cx="${x+r*.72*Math.sin(i*Math.PI/6)}" cy="${y-r*.72*Math.cos(i*Math.PI/6)}" r="${r*.06}" fill="#1B264F"/>`).join('')}<g stroke="#1B264F" stroke-linecap="round" stroke-width="${r*.11}"><path d="M${x} ${y} L${x+r*.42*Math.sin(h*Math.PI/6)} ${y-r*.42*Math.cos(h*Math.PI/6)}"/><path d="M${x} ${y} L${x+r*.62*Math.sin(m*Math.PI/30)} ${y-r*.62*Math.cos(m*Math.PI/30)}"/></g><circle cx="${x}" cy="${y}" r="${r*.09}" fill="#D81E4A"/></g>`;
const block=(x,y,s,c,r=0,l='')=>`<g transform="translate(${x} ${y}) rotate(${r})"><rect x="${-s/2}" y="${-s}" width="${s}" height="${s}" rx="${s*.14}" fill="${c}"/><rect x="${-s/2+s*.14}" y="${-s+s*.14}" width="${s*.72}" height="${s*.72}" rx="${s*.1}" fill="#fff" opacity=".22"/></g>`;
const hut=(x,y,r,c,c2)=>`<g transform="translate(${x} ${y}) rotate(${r})"><path d="M-70 0 L0 -150 L70 0 Q0 26 -70 0Z" fill="${c}"/><path d="M-46 -46 Q0 -22 46 -46 L34 -74 Q0 -54 -34 -74Z" fill="${c2}"/><circle cx="0" cy="-154" r="22" fill="#fff"/></g>`;
const langhaar=(c)=>`<path d="M140 300 Q130 130 300 124 Q470 130 462 300 Q474 440 450 500 Q400 520 390 420 L210 420 Q200 500 150 470 Q128 420 140 300Z" fill="${c}"/>`;
const bart=(c)=>`<path d="M152 330 Q160 446 300 450 Q440 446 448 330 Q420 366 372 352 Q300 330 228 352 Q180 366 152 330Z" fill="${c}"/>`;
const ente=(x,y,s,c='#FFD54A')=>`<g transform="translate(${x} ${y}) scale(${s})"><path d="M-70 0 Q-96 -46 -60 -30 Q-30 -44 10 -40 Q60 -30 56 6 Q46 46 -10 46 Q-62 44 -70 0Z" fill="${c}"/><circle cx="46" cy="-58" r="36" fill="${c}"/><path d="M76 -62 L110 -52 L76 -40Z" fill="#E8641B"/><circle cx="56" cy="-66" r="6" fill="#2E2A3A"/><path d="M-40 -4 Q-10 26 24 -2" stroke="#E6A91E" stroke-width="8" fill="none" stroke-linecap="round"/></g>`;
const teddyHut=(x,y,s,r)=>teddy(x,y,s,r)+`<g transform="translate(${x} ${y}) rotate(${r}) scale(${s})">${hut(0,-82,0,'#00A3C4','#F6A620')}</g>`;
const scenes={
 '2027-01-01-alltags-tipp-gute-vorsaetze':{text:'Brauchen Eltern einen VORSATZ?',acc:'#F6A620',
  back:`<g fill="#fff" opacity=".2">${star(250,140,34)}${star(150,300,22)}</g>`,
  art:()=>`
   <g transform="rotate(3 760 330)"><rect x="560" y="60" width="400" height="540" rx="22" fill="#000" opacity=".12" transform="translate(12 14)"/><rect x="560" y="60" width="400" height="540" rx="22" fill="#fff"/><rect x="690" y="36" width="140" height="48" rx="14" fill="#00A3C4"/>
   ${[[170,'#72B52B',1],[320,'#C94B8F',1],[470,'#00A3C4',0]].map(([y,c,k])=>`<rect x="600" y="${y-44}" width="88" height="88" rx="18" fill="${c}" opacity=".22"/><rect x="600" y="${y-44}" width="88" height="88" rx="18" fill="none" stroke="${c}" stroke-width="9"/>${k?`<path d="M618 ${y} L640 ${y+24} L674 ${y-24}" stroke="${c}" stroke-width="15" fill="none" stroke-linecap="round" stroke-linejoin="round"/>`:''}`).join('')}
   <circle cx="800" cy="170" r="46" fill="#D81E4A"/><path d="M756 158 Q800 184 844 158M800 124 V216" stroke="#fff" stroke-width="9" fill="none"/>
   <rect x="772" y="270" width="56" height="100" rx="12" fill="#1B264F"/><rect x="780" y="282" width="40" height="70" rx="4" fill="#8FD3F4"/><path d="M752 370 L848 270" stroke="#D81E4A" stroke-width="14" stroke-linecap="round"/>
   ${star(800,472,46,'#F6A620')}</g>
   ${torso(370,390,370,540,'#5FA8A3','#5FA8A3')}${neck(370,350,D.sh)}
   ${at(370,225,1,6,langhaar('#2A1C14')+head({...D,hair:'#2A1C14',mood:'happy',gaze:15,gazeY:3}))}
   ${arm('M500 540 Q600 600 590 500','#6DB8B2',80)}
   <g transform="translate(604 452) rotate(38)"><rect x="-11" y="-86" width="22" height="130" rx="6" fill="#C94B8F"/><path d="M-11 -86 L0 -116 L11 -86Z" fill="#F4C9A8"/></g>${hand(588,466,D.skin,44,38,-30)}
   ${body(170,440,'#F2B84B','#E39E2E',M1,-3,270)}
   ${teddy(210,780,.75,-6)}
   ${arm('M66 660 Q40 780 130 800','#E9AA38',58)}${hand(146,800,M1.skin)}
   ${at(170,430,.84,5,head({...M1,hair:'#1E1A1A',style:'curly',mood:'happy',gaze:15,gazeY:-6}))}`},
 '2027-01-01-freitagsfrage-mitternacht':{text:'Durfte dein Kind bis MITTERNACHT aufbleiben?',acc:'#C94B8F',
  back:`<rect x="560" y="120" width="380" height="400" rx="20" fill="#1B264F"/><path d="M750 120 V520M560 320 H940" stroke="#fff" stroke-width="14" opacity=".85"/><rect x="560" y="120" width="380" height="400" rx="20" fill="none" stroke="#fff" stroke-width="16" opacity=".85"/>
   <g stroke-width="10" stroke-linecap="round"><g stroke="#F6A620">${[0,45,90,135,180,225,270,315].map(a=>`<path d="M${655+26*Math.cos(a*Math.PI/180)} ${215+26*Math.sin(a*Math.PI/180)} L${655+62*Math.cos(a*Math.PI/180)} ${215+62*Math.sin(a*Math.PI/180)}"/>`).join('')}</g><g stroke="#72D0E8">${[0,45,90,135,180,225,270,315].map(a=>`<path d="M${845+22*Math.cos(a*Math.PI/180)} ${420+22*Math.sin(a*Math.PI/180)} L${845+54*Math.cos(a*Math.PI/180)} ${420+54*Math.sin(a*Math.PI/180)}"/>`).join('')}</g></g>`,
  art:()=>`
   ${clock(830,190,118,12,0)}
   ${body(400,330,'#8FB3E8','#7AA0D8',D)}
   ${teddyHut(640,640,.95,10)}
   ${arm('M286 560 Q196 640 170 500','#7FA6E0',62)}${hand(166,474,D.skin,40,38)}
   <g transform="translate(150 430) rotate(-16)"><rect x="-8" y="-10" width="16" height="90" rx="6" fill="#fff"/>${star(0,-34,44,'#F6A620')}</g>
   ${arm('M514 560 Q560 700 620 706','#7FA6E0',62)}${hand(632,704,D.skin)}
   ${at(400,320,.95,-4,head({...D,hair:'#3B2A20',style:'pigtails',mood:'sleepy'}))}
   ${hut(398,186,-5,'#F6A620','#D81E4A')}`},
 '2027-01-02-musik-idee-stopptanz':{text:'Kann dein Kind nicht STILLSITZEN?',acc:'#72B52B',
  back:`<g opacity=".9">${note2(440,190,1.05,-6)}${note(640,120,1,12)}${note(170,170,.9,-14)}</g>`,
  art:()=>`
   <ellipse cx="540" cy="800" rx="470" ry="46" fill="#000" opacity=".16"/>
   ${teddy(540,610,.9,0,'M-50 45 L-112 -10M50 45 L112 -10')}
   ${arm('M170 530 Q40 460 52 300','#E9AA38',62)}${hand(50,268,N.skin,40,40)}
   ${body(270,330,'#F2B84B','#E39E2E',N,-7)}
   ${arm('M382 520 Q450 470 440 380','#E9AA38',62)}${hand(440,352,N.skin,40,40)}
   ${at(258,320,.93,-10,head({...N,hair:'#1E1A1A',style:'short',mood:'happy',gaze:12}))}
   ${arm('M700 520 Q632 460 650 380','#B53F7E',62)}${hand(652,352,L.skin,40,40)}
   ${body(820,340,'#C94B8F','#A83B76',L,7)}
   ${arm('M920 530 Q1050 470 1030 310','#B53F7E',62)}${hand(1032,278,L.skin,40,40)}
   ${at(832,330,.93,10,head({...L,hair:'#7A4A2A',style:'pigtails',mood:'happy',gaze:-12}))}
   <g stroke="#fff" stroke-width="12" stroke-linecap="round"><path d="M20 210 L4 184M66 200 L62 168M1012 212 L1008 180M1058 218 L1072 192"/></g>`},
 '2027-01-02-musik-idee-alle-meine-entchen':{text:'Singst du für dein Kind zu TIEF?',acc:'#F6A620',
  back:`<g opacity=".95">${note(530,120,1.1,8)}${note2(470,290,.9,-8)}</g>`,
  art:()=>`
   ${torso(790,390,400,520,'#5FA8A3','#5FA8A3')}${neck(790,350,D.sh)}
   ${at(790,230,1,6,langhaar('#2A1C14')+head({...D,hair:'#2A1C14',mood:'sing',gaze:-15,gazeY:6}))}
   ${body(300,350,'#C94B8F','#A83B76',L)}
   ${at(300,340,.95,-7,head({...L,hair:'#3B2A20',style:'pigtails',mood:'sing',gaze:14,gazeY:-5}))}
   ${arm('M610 520 Q520 640 440 640','#6DB8B2',84)}${hand(424,640,D.skin,44,38)}
   ${arm('M186 580 Q140 680 236 700','#B53F7E',62)}${hand(252,700,L.skin)}
   <path d="M40 760 Q100 730 160 760 T280 760 T400 760 T520 760 T640 760 T760 760 T880 760 T1000 760 T1120 760 V920 H-40 Z" fill="#00A3C4"/>
   ${ente(330,742,1.05)}${ente(560,748,.85)}${ente(750,752,.72)}${ente(910,756,.62)}
   <path d="M40 800 Q100 776 160 800 T280 800 T400 800 T520 800 T640 800 T760 800 T880 800 T1000 800 T1120 800" stroke="#fff" stroke-width="8" opacity=".5" fill="none"/>`},
 '2027-01-03-mythos-trocken-mit-drei':{text:'Muss dein Kind mit 3 TROCKEN sein?',acc:'#00A3C4',
  back:`<g fill="#fff" opacity=".16">${[0,1,2,3,4,5].map(i=>[0,1,2,3].map(j=>`<rect x="${100+i*150}" y="${40+j*130}" width="136" height="116" rx="10"/>`).join('')).join('')}</g>`,
  art:()=>`
   <ellipse cx="560" cy="780" rx="450" ry="44" fill="#000" opacity=".16"/>
   <path d="M600 600 H920 Q936 600 930 630 L900 770 Q894 800 860 800 H660 Q626 800 620 770 L590 630 Q584 600 600 600Z" fill="#fff"/><path d="M880 610 Q880 500 940 480 Q980 480 972 540 L930 640Z" fill="#fff"/><ellipse cx="760" cy="606" rx="176" ry="34" fill="#DDE6F2"/>
   ${teddy(760,430,1.18,0)}
   <path d="M590 620 Q760 674 930 620 L900 770 Q894 800 860 800 H660 Q626 800 620 770Z" fill="#fff"/><path d="M660 700 Q760 736 860 700" stroke="#C9D6E8" stroke-width="12" fill="none" stroke-linecap="round"/>
   ${body(300,320,'#F2B84B','#E39E2E',L)}
   ${arm('M184 560 Q120 680 200 740','#E9AA38',62)}${hand(212,748,L.skin)}
   ${arm('M414 560 Q470 620 430 480','#E9AA38',62)}${hand(416,452,L.skin,40,36,30)}
   ${at(300,310,.95,5,head({...L,hair:'#8A3B1E',style:'curly',mood:'doubt',gaze:17,gazeY:6}))}`},
 '2027-01-03-mythos-weinen-nach-ferien':{text:'Weint dein Kind nach den FERIEN?',acc:'#D81E4A',wort:'#F2506F',
  back:`<g fill="#000" opacity=".15"><rect x="130" y="110" width="290" height="800" rx="16"/></g><g fill="#fff" opacity=".2"><rect x="165" y="150" width="220" height="210" rx="12"/><circle cx="386" cy="520" r="16"/></g>`,
  art:()=>`
   ${torso(790,400,430,520,'#3E5C9A','#3E5C9A')}${neck(780,352,M1.sh)}
   ${at(770,225,1.02,-9,bart('#4A3324')+head({...M1,hair:'#4A3324',mood:'look',gaze:-15,gazeY:9}))}
   ${teddy(196,500,.62,-12,'M-55 50 L-120 10M55 50 L100 90')}
   <rect x="180" y="500" width="150" height="250" rx="50" fill="#00A3C4"/><rect x="196" y="600" width="60" height="100" rx="18" fill="#0089A6"/>
   ${body(400,370,'#72B52B','#5E9A20',L,4)}
   ${arm('M296 580 Q300 690 480 640','#66A826',62)}${hand(500,634,L.skin)}
   ${arm('M510 560 Q590 560 640 500','#66A826',62)}${hand(660,486,L.skin,40,36,-30)}
   ${at(400,360,.95,7,head({...L,hair:'#E0A83C',browC:'#B9822A',mood:'cry',tears:1}))}
   ${arm('M970 540 Q900 760 560 690','#4A6AAC',86)}${hand(530,684,M1.skin,46,40,10)}
`},
 '2027-01-04-wiki-wort-flow':{text:'Trödelt dein Kind jeden MORGEN?',acc:'#C94B8F',
  back:`<g fill="#000" opacity=".12"><rect x="90" y="470" width="900" height="16"/></g>`,
  art:()=>`
   ${clock(560,130,104,8,5)}
   ${torso(850,340,380,560,'#F4F1EA','#F4F1EA')}${neck(850,300,L.sh)}
   ${at(850,180,.98,-7,langhaar('#7A3E22')+head({...L,hair:'#7A3E22',mood:'doubt',gaze:-15,gazeY:9}))}
   ${arm('M700 480 Q640 430 610 330','#E4DFD2',78)}${hand(604,296,L.skin,42,42)}
   <g transform="translate(960 640)"><path d="M-90 -90 Q0 -130 90 -90 L110 170 H-110Z" fill="#00A3C4"/><path d="M0 -104 V170" stroke="#fff" stroke-width="9" opacity=".8"/><path d="M-40 -108 Q0 -70 40 -108" stroke="#0089A6" stroke-width="16" fill="none" stroke-linecap="round"/></g>
   ${arm('M1010 480 Q1050 560 990 560','#E4DFD2',78)}${hand(966,552,L.skin,42,36)}
   ${body(270,390,'#8FB3E8','#7AA0D8',D)}
   ${block(560,840,104,'#F6A620')}${block(560,736,104,'#72B52B',3)}${block(556,632,104,'#00A3C4',-3)}${block(700,840,92,'#D81E4A',6)}
   ${arm('M160 610 Q130 740 230 760','#7FA6E0',62)}${hand(246,762,D.skin)}
   ${arm('M386 600 Q440 600 480 540','#7FA6E0',62)}
   ${block(546,530,96,'#F6A620',-9)}${hand(494,520,D.skin,40,36,-30)}
   ${at(270,380,.95,6,head({...D,hair:'#1E1A1A',style:'pigtails',mood:'happy',gaze:16,gazeY:8}))}`},
 '2027-01-04-wiki-wort-lernen-am-modell':{text:'Macht dein Kind dir alles NACH?',acc:'#72B52B',
  back:`<g fill="#000" opacity=".12"><rect x="430" y="90" width="230" height="230" rx="16"/></g><g fill="#fff" opacity=".22"><rect x="450" y="110" width="190" height="190" rx="10"/></g>`,
  art:()=>`
   ${torso(800,390,420,520,'#C94B8F','#C94B8F')}${neck(800,350,M1.sh)}
   ${at(800,220,1.02,8,langhaar('#2A1C14')+head({...M1,hair:'#2A1C14',mood:'happy',gaze:-15,gazeY:5}))}
   ${arm('M980 520 Q1070 420 990 280','#B53F7E',80)}<g transform="rotate(12 972 200)"><rect x="936" y="90" width="68" height="200" rx="18" fill="#1B264F" stroke="#fff" stroke-width="6"/></g>${hand(984,250,M1.skin,42,46,10)}
   ${arm('M620 540 Q560 660 640 700','#B53F7E',80)}${hand(660,704,M1.skin,44,38)}
   ${body(290,370,'#F2B84B','#E39E2E',M1)}
   ${teddy(360,690,.8,8)}
   ${at(290,360,.95,-8,head({...M1,hair:'#2A1C14',style:'curly',mood:'happy',gaze:15,gazeY:-4}))}
   ${arm('M176 580 Q70 520 108 410','#E9AA38',62)}<g transform="rotate(-10 128 350)">${block(128,420,64,'#00A3C4')}${block(128,356,64,'#D81E4A')}</g>${hand(116,378,M1.skin,38,42,-10)}
   ${arm('M404 580 Q470 700 410 730','#E9AA38',62)}${hand(396,734,M1.skin)}
   <g stroke="#fff" stroke-width="12" stroke-linecap="round"><path d="M1046 170 L1072 156M1048 220 H1076M52 300 L28 286M46 350 H18"/></g>`},
 'karussell-anziehen':{text:'Will dein Kind sich nicht ANZIEHEN?',acc:'#00A3C4',
  back:`<g fill="#000" opacity=".15"><rect x="100" y="110" width="880" height="20" rx="10"/></g><g fill="#fff" opacity=".25"><circle cx="500" cy="140" r="14"/><circle cx="620" cy="140" r="14"/></g>`,
  art:()=>`
   ${torso(850,370,380,540,'#72B52B','#72B52B')}${neck(850,330,L.sh)}
   ${at(840,210,1,-8,head({...L,hair:'#5A3A22',mood:'look',gaze:-15,gazeY:8}))}
   <g transform="translate(610 610)"><path d="M-110 -120 Q0 -170 110 -120 L170 40 L120 66 L104 20 L112 200 H-112 L-104 20 L-120 66 L-170 40Z" fill="#D81E4A"/><path d="M0 -140 V200" stroke="#fff" stroke-width="10"/><path d="M-70 -138 Q0 -70 70 -138" stroke="#A8163A" stroke-width="22" fill="none" stroke-linecap="round"/><path d="M-80 90 H-30M30 90 H80" stroke="#A8163A" stroke-width="12" stroke-linecap="round"/></g>
   ${arm('M1000 520 Q940 640 740 520','#66A826',78)}${hand(718,502,L.skin,42,38)}
   ${body(260,340,'#F2B84B','#E39E2E',M1,-3)}
   ${arm('M146 580 Q180 700 350 640','#E9AA38',62)}${arm('M374 580 Q350 690 180 650','#DD9C2A',62)}${hand(366,630,M1.skin)}${hand(166,640,M1.skin)}
   ${at(255,330,.95,-8,head({...M1,hair:'#3B2A20',style:'short',mood:'angry',gaze:-14,gazeY:-3}))}
   ${teddy(440,790,.6,-8)}`},
 'karussell-schlafen':{text:'Will dein Kind abends nicht SCHLAFEN?',acc:'#C94B8F',
  back:`<rect x="620" y="60" width="320" height="330" rx="18" fill="#1B264F"/><path d="M842 150 A74 74 0 1 0 842 290 A92 92 0 0 1 842 150Z" fill="#F6D27A"/>${star(690,130,16,'#F6D27A')}${star(890,330,14,'#F6D27A')}<rect x="620" y="60" width="320" height="330" rx="18" fill="none" stroke="#fff" stroke-width="14" opacity=".85"/>`,
  art:()=>`
   <path d="M60 420 Q60 340 140 340 H200 V900 H60Z" fill="#8A5637"/><rect x="60" y="640" width="980" height="270" rx="30" fill="#A8693F"/>
   <rect x="110" y="500" width="330" height="190" rx="80" fill="#fff"/>
   ${arm('M330 520 Q220 440 236 320','#7FA6E0',62)}${hand(238,290,L.skin,40,40)}
   ${body(450,340,'#8FB3E8','#7AA0D8',L)}
   ${arm('M570 520 Q680 450 664 330','#7FA6E0',62)}${hand(662,300,L.skin,40,40)}
   ${at(450,330,.95,4,head({...L,hair:'#5A3A22',style:'pigtails',mood:'happy',gaze:0}))}
   ${teddy(800,560,1,8)}
   <path d="M90 690 Q240 610 420 660 Q620 700 800 650 Q960 620 1040 680 V910 H90Z" fill="#F6A620"/><g fill="#fff" opacity=".45">${[[220,760],[380,820],[540,760],[700,820],[860,750],[960,840]].map(([x,y])=>star(x,y,24)).join('')}</g>`}};

(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const [k,c] of Object.entries(scenes)){ if(process.argv[4]&&!k.includes(process.argv[4]))continue;
 const words=c.text.split(' ').map(w=>/[A-ZÄÖÜ]{2,}/.test(w)?`<b>${w}</b>`:w).join(' ');const n=c.text.length,f0=n<=22?150:n<=30?136:n<=40?120:104;
 await p.setContent('');const tmp=path.join(OUT,'_tmp.html');
 fs.writeFileSync(tmp,`<meta charset=utf8><style>@font-face{font-family:O;src:url(file://${FONT})}body{margin:0;width:1080px;height:1920px;background:${NAVY};font-family:O;font-weight:700;color:#fff;position:relative;overflow:hidden}.q{position:absolute;top:480px;left:60px;right:60px;height:460px;display:flex;align-items:center;justify-content:center;text-align:center;line-height:1.1}.q b{color:${c.wort||c.acc}}svg{position:absolute;left:0;top:1010px;overflow:visible}</style>${logo}<div class=q><div>${words}</div></div>
 <svg width=1080 height=910 viewBox="0 0 1080 910"><clipPath id=dc><circle cx=540 cy=450 r=450 /></clipPath><circle cx=540 cy=450 r=450 fill="${c.acc}" opacity=.9 /><g clip-path="url(#dc)">${c.back}</g>${c.art()}</svg>`);
 await p.goto('file://'+tmp);await p.evaluate(()=>document.fonts.ready);
 let ok=false;for(let z=f0;z>=84;z-=6){ok=await p.evaluate(z=>{const q=document.querySelector('.q');q.style.fontSize=z+'px';const d=q.firstElementChild;return d.scrollWidth<=960&&[...d.querySelectorAll('b')].every(b=>b.getBoundingClientRect().width<=960)&&d.getBoundingClientRect().height<=450},z);if(ok)break;}
 if(!ok)throw Error('Text zu groß '+k);await p.screenshot({path:path.join(OUT,k+'.jpg'),type:'jpeg',quality:92});fs.unlinkSync(tmp);}
await b.close();})();
