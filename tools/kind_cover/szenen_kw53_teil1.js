// Szenen für die Cover 28.–31.12.2026
const {kind,strahl,fenster,uhr,head,at,teddy,arm,hand,torso,neck,gross,note,stern,SK}=require('./figuren.js');
const {hell,mittel,braun,dunkel}=SK;
const klotz=(x,y,c,r=0,g=1)=>`<g transform="translate(${x} ${y}) rotate(${r}) scale(${g})"><rect x="-46" y="-46" width="92" height="92" rx="12" fill="${c}"/><rect x="-32" y="-32" width="64" height="64" rx="8" fill="#fff" opacity=".28"/></g>`;
const auto=(x,y,s,c,r=0)=>`<g transform="translate(${x} ${y}) rotate(${r}) scale(${s})"><path d="M-120 0 V-52 H-60 L-30 -108 H60 L92 -52 H124 V0Z" fill="${c}"/><path d="M-36 -56 L-14 -94 H14 V-56ZM28 -94 H52 L74 -56 H28Z" fill="#DDF3FA"/><circle cx="-66" cy="4" r="30" fill="#1B2550"/><circle cx="72" cy="4" r="30" fill="#1B2550"/><circle cx="-66" cy="4" r="12" fill="#fff"/><circle cx="72" cy="4" r="12" fill="#fff"/></g>`;
const hut=(c,p)=>`<path d="M216 176 L300 -20 L384 176 Q300 140 216 176Z" fill="${c}"/><g fill="${p}"><circle cx="296" cy="60" r="13"/><circle cx="270" cy="122" r="13"/><circle cx="328" cy="112" r="13"/></g><circle cx="300" cy="-22" r="24" fill="${p}"/>`;
const rakete=(x,y,s,c)=>`<g transform="translate(${x} ${y}) scale(${s})" stroke="${c}" stroke-width="10" stroke-linecap="round">${[0,45,90,135,180,225,270,315].map(w=>`<path transform="rotate(${w})" d="M0 -20 V-62"/>`).join('')}${[22,67,112,157,202,247,292,337].map(w=>`<path transform="rotate(${w})" d="M0 -50 V-54"/>`).join('')}</g>`;
module.exports={
'2026-12-28-wiki-wort-regression':{text:'Will dein Kind wieder BABY sein?',acc:'#00A3C4',
 art:()=>{const schn=`<ellipse cx="300" cy="372" rx="46" ry="32" fill="#F6A620"/><circle cx="300" cy="372" r="15" fill="#fff"/><path d="M280 384 Q300 432 320 384" stroke="#fff" stroke-width="10" fill="none"/>`;
  const o={...hell,hair:'#3B2A20',style:'curly',mood:'doubt',top:'#F2B84B',top2:'#E39E2E',gaze:17,gazeY:3,r:6,extra:schn};
  return `${torso(840,330,390,600,'#C94B8F','#C94B8F')}${neck(840,292,hell.sh)}
  ${gross(824,166,-8,{...hell,hair:'#3B2A20',style:'lang',mood:'happy',gaze:-10,gazeY:12},.9)}
  <path d="M600 610 Q590 450 720 430 Q900 450 960 590 Q930 700 780 700 Q640 700 600 610Z" fill="#FFF3D6"/>
  ${at(700,478,.5,-16,head({...hell,hair:'#8A6A4A',style:'baby',mood:'sleep'}))}
  <path d="M640 600 Q740 540 900 480 Q980 560 950 620 Q900 720 770 716 Q650 700 640 600Z" fill="#FFE6A8"/>
  ${arm('M1000 450 Q1030 670 720 660','#A83C76',80)}${hand(694,656,hell.skin,42,36,8)}
  ${kind(270,o,teddy(262,640,.8,-6)+arm('M174 560 Q140 700 226 708','#E9AA38',62)+hand(242,706,hell.skin)+arm('M366 555 Q396 700 300 714','#E9AA38',62)+hand(290,712,hell.skin))}`}},
'2026-12-28-wiki-wort-parallelspiel':{text:'Spielt dein Kind nur NEBEN anderen?',acc:'#72B52B',
 art:()=>{const o={...mittel,hair:'#1E1A1A',style:'pigtails',mood:'happy',top:'#C94B8F',top2:'#A83B76',gaze:-14,gazeY:11,r:-7};
  const q={...hell,hair:'#E0A83C',browC:'#B9822A',style:'short',mood:'happy',top:'#00A3C4',top2:'#008CA8',gaze:14,gazeY:11,r:7};
  return `${kind(330,o)}${kind(750,q)}
  ${teddy(540,520,.85,0)}
  ${klotz(130,640,'#F6A620',-3)}${klotz(136,546,'#D81F4C',4)}${klotz(128,452,'#00A3C4',-5)}
  ${arm('M236 550 Q190 560 196 470','#A83B76',62)}${hand(192,440,mittel.skin,38,34)}
  ${arm('M420 560 Q400 690 240 660','#B8437F',62)}${hand(222,652,mittel.skin,38,34)}
  ${auto(930,640,.95,'#D81F4C')}
  ${arm('M844 550 Q900 540 914 530','#008CA8',62)}${hand(930,526,hell.skin,38,34)}
  ${arm('M660 560 Q680 700 800 650','#0095B4',62)}${hand(818,640,hell.skin,38,34)}
  <path d="M-20 700 H1100 V920 H-20Z" fill="#1B264F" opacity=".22"/>`}},
'2026-12-29-eltern-fragen-einschlafritual-teil-2':{text:'Steht dein Kind immer wieder AUF?',acc:'#F5A623',
 art:()=>{const o={...mittel,hair:'#5A3A22',style:'short',mood:'happy',top:'#7FA7D9',top2:'#6A92C6',punkte:1,gaze:15,gazeY:0,r:-6};
  return `<rect x="40" y="10" width="480" height="900" rx="12" fill="#F4F1EA"/><rect x="72" y="42" width="416" height="870" fill="#16204A"/>
  <path d="M410 90 a44 44 0 1 0 34 70 a36 36 0 1 1 -34 -70Z" fill="#FFD25E"/>${stern(120,110,.55,'#FFD25E')}${stern(300,84,.4,'#FFD25E')}${stern(440,260,.4,'#FFD25E')}
  <rect x="600" y="330" width="500" height="600" rx="90" fill="#C94B8F"/><rect x="560" y="560" width="130" height="360" rx="56" fill="#A83C76"/>
  ${torso(860,350,340,600,'#5FA8A3','#5FA8A3')}${neck(856,312,mittel.sh)}
  ${gross(848,192,-8,{...mittel,hair:'#3A2416',style:'lang',mood:'bored',gaze:-15,gazeY:4},.88)}
  ${arm('M1000 470 Q1020 660 760 610','#4E8F8B',76)}${arm('M724 480 Q650 600 690 590','#6DB8B2',70)}
  <rect x="664" y="500" width="100" height="92" rx="14" fill="#fff"/><path d="M664 520 q-42 4 -36 34 q8 26 38 18" stroke="#fff" stroke-width="14" fill="none"/><path d="M692 484 q-10 -22 4 -40M730 484 q-10 -22 4 -40" stroke="#fff" stroke-width="8" fill="none" stroke-linecap="round" opacity=".8"/>
  ${hand(730,604,mittel.skin,44,34)}
  ${kind(284,o,arm('M186 555 Q120 610 168 650','#6F98CC',62)+arm('M382 550 Q440 540 470 470','#6F98CC',62)+hand(478,440,mittel.skin,36,38))}
  ${teddy(150,560,.72,-12)}${hand(176,632,mittel.skin,36,32)}`}},
'2026-12-29-eltern-fragen-angst-vor-feuerwerk':{text:'Hat dein Kind Angst vor FEUERWERK?',acc:'#D81F4C',
 art:()=>{const o={...braun,hair:'#1E1A1A',style:'curly',mood:'doubt',top:'#7FA7D9',top2:'#6A92C6',gaze:16,gazeY:-6,r:-7};
  return `${fenster(560,10,440,470,`${rakete(690,130,1.25,'#FFD25E')}${rakete(890,220,1.1,'#7FD3E6')}${rakete(680,350,.9,'#F58BB8')}${rakete(860,400,.7,'#9BE05A')}`)}
  <path d="M60 930 Q20 560 110 330 Q170 90 330 96 Q500 100 550 330 Q640 560 610 930Z" fill="#00A3C4"/>
  <path d="M60 930 Q20 560 110 330 Q170 90 330 96 Q500 100 550 330 Q640 560 610 930 H560 Q590 560 508 340 Q460 140 330 140 Q200 140 152 340 Q80 560 108 930Z" fill="#008CA8"/>
  <g fill="#fff" opacity=".5"><circle cx="100" cy="560" r="12"/><circle cx="84" cy="700" r="12"/><circle cx="578" cy="560" r="12"/><circle cx="594" cy="700" r="12"/></g>
  ${kind(330,{...o,w:280},teddy(330,630,.95,-4)+arm('M242 560 Q196 690 268 712','#6F98CC',62)+hand(284,706,braun.skin)+arm('M420 556 Q466 690 392 712','#6F98CC',62)+hand(376,706,braun.skin))}
  <path d="M30 760 Q180 700 210 930 H30ZM630 760 Q480 700 450 930 H630Z" fill="#00B4D6"/>`}},
'2026-12-30-5-minuten-idee-silvester-countdown':{text:'Wie feiert dein Kind SILVESTER?',acc:'#F6A620',
 art:()=>{const o={...hell,hair:'#5A3A22',style:'pigtails',mood:'happy',top:'#00A3C4',top2:'#008CA8',r:-5,extra:hut('#C94B8F','#FFE08A')};
  const konf=[[90,120,'#D81F4C'],[180,40,'#72B52B'],[270,130,'#fff'],[330,-10,'#00A3C4'],[770,0,'#D81F4C'],[850,110,'#fff'],[930,30,'#72B52B'],[1000,150,'#C94B8F'],[700,120,'#72B52B'],[130,240,'#C94B8F'],[960,260,'#00A3C4'],[60,330,'#72B52B'],[1030,330,'#D81F4C'],[880,300,'#D81F4C'],[220,220,'#D81F4C']];
  return `${konf.map(([x,y,c],i)=>`<rect x="${x}" y="${y}" width="${i%2?34:20}" height="${i%2?14:20}" rx="${i%2?6:10}" fill="${c}" transform="rotate(${i*37} ${x} ${y})"/>`).join('')}
  ${kind(520,o)}
  <g transform="translate(520 660)"><path d="M-150 -90 H150 V20 Q150 60 110 60 H-110 Q-150 60 -150 20Z" fill="#C3C9D6"/><rect x="-166" y="-108" width="332" height="30" rx="15" fill="#E3E7EF"/><path d="M-150 -40 H-196 M150 -40 H196" stroke="#8D96AA" stroke-width="22" stroke-linecap="round"/></g>
  ${arm('M426 545 Q330 570 330 470','#008CA8',62)}<path d="M326 450 L256 306" stroke="#A5673F" stroke-width="17" stroke-linecap="round"/><ellipse cx="246" cy="286" rx="30" ry="42" fill="#A5673F" transform="rotate(-26 246 286)"/>${hand(330,440,hell.skin,38,38)}
  ${arm('M614 545 Q730 560 740 430','#008CA8',62)}<path d="M746 410 L820 270" stroke="#A5673F" stroke-width="17" stroke-linecap="round"/><ellipse cx="830" cy="250" rx="30" ry="42" fill="#A5673F" transform="rotate(28 830 250)"/>${hand(744,396,hell.skin,38,38)}
  ${teddy(185,560,.95,-8)}<g transform="translate(172 468) rotate(-8) scale(.55) translate(-300 -170)">${hut('#72B52B','#fff')}</g>
  <g transform="translate(915 640)"><path d="M-56 -170 H56 L44 0 H-44Z" fill="#fff" opacity=".9"/><path d="M-50 -110 H50 L42 -8 H-42Z" fill="#D81F4C"/><path d="M14 -110 L44 -240" stroke="#72B52B" stroke-width="13" stroke-linecap="round"/></g>
  `}},
'2026-12-30-5-minuten-idee-aufraeumen':{text:'Will dein Kind nicht AUFRÄUMEN?',acc:'#00A3C4',
 art:()=>{const o={...hell,hair:'#8A3B1E',style:'short',mood:'angry',top:'#72B52B',top2:'#5E9A22',gaze:-14,gazeY:3,r:-8};
  return `${torso(840,322,360,620,'#F2B84B','#F2B84B')}${neck(836,284,braun.sh)}
  ${gross(824,164,-7,{...braun,hair:'#1E1A1A',style:'curly',mood:'doubt',gaze:-15,gazeY:7},.88)}
  <path d="M630 470 H1010 L986 660 H654Z" fill="#C98A52"/><rect x="612" y="450" width="416" height="40" rx="12" fill="#DDA36C"/><rect x="760" y="540" width="120" height="36" rx="18" fill="#925833"/>
  ${arm('M1000 440 Q1064 540 1010 566','#E39E2E',72)}${hand(1000,574,braun.skin,40,36)}${arm('M690 420 Q610 500 632 552','#E39E2E',72)}${hand(640,568,braun.skin,40,36)}
  ${kind(290,o,arm('M190 560 Q190 660 380 610','#5E9A22',66)+arm('M392 560 Q392 676 212 636','#65A524',66)+hand(204,634,hell.skin,36,32)+hand(386,600,hell.skin,34,30))}
  ${teddy(488,560,.62,24)}${klotz(80,620,'#D81F4C',-12,.9)}${klotz(56,520,'#F6A620',10,.7)}${auto(540,716,.6,'#D81F4C',-4)}${klotz(130,710,'#C94B8F',14,.9)}${klotz(410,740,'#F6A620',-8,.9)}${klotz(690,740,'#72B52B',9,.9)}`}},
'2026-12-31-wiki-wort-zeitgefuehl':{text:'Fragt dein Kind: Wie LANGE noch?',acc:'#C94B8F',
 art:()=>{const o={...dunkel,hair:'#5C3A21',style:'curly',mood:'bored',top:'#F2B84B',top2:'#E39E2E',gaze:14,gazeY:3,r:10,dx:14,dy:34};
  return `${uhr(560,96,82,7,20)}${kind(290,o)}
  <rect x="-20" y="640" width="1120" height="290" fill="#A5673F"/><rect x="-20" y="622" width="1120" height="38" fill="#C98A52"/>
  <g transform="translate(800 622)"><rect x="-130" y="-34" width="260" height="34" rx="14" fill="#7A4A2E"/><rect x="-130" y="-520" width="260" height="34" rx="14" fill="#7A4A2E"/><path d="M-112 -486 V-34M112 -486 V-34" stroke="#925833" stroke-width="16"/>
   <path d="M-86 -486 H86 Q86 -340 16 -262 Q86 -180 86 -34 H-86 Q-86 -180 -16 -262 Q-86 -340 -86 -486Z" fill="#E6F6FB"/><path d="M-66 -400 H66 Q52 -320 10 -270 H-10 Q-52 -320 -66 -400Z" fill="#F6A620"/><path d="M0 -270 V-90" stroke="#F6A620" stroke-width="9"/><path d="M-80 -38 Q-60 -110 0 -128 Q60 -110 80 -38Z" fill="#F6A620"/></g>
  ${teddy(560,530,.74,6)}
  ${arm('M176 590 Q120 660 210 660','#E9AA38',66)}${arm('M400 590 Q470 640 400 660','#E9AA38',66)}
  ${hand(232,650,dunkel.skin,40,34)}${hand(386,650,dunkel.skin,40,34)}`}},
'2026-12-31-wiki-wort-reizueberflutung':{text:'Wird deinem Kind alles zu VIEL?',acc:'#72B52B',
 art:()=>{const o={...hell,hair:'#3B2A20',style:'short',mood:'autsch',top:'#C94B8F',top2:'#A83B76'};
  const box=(x,y,s,r)=>`<g transform="translate(${x} ${y}) rotate(${r}) scale(${s})"><rect x="-80" y="-120" width="160" height="240" rx="20" fill="#1B2550" stroke="#fff" stroke-width="8"/><circle cx="0" cy="-60" r="32" fill="#7FD3E6"/><circle cx="0" cy="-60" r="12" fill="#1B2550"/><circle cx="0" cy="40" r="54" fill="#7FD3E6"/><circle cx="0" cy="40" r="22" fill="#1B2550"/></g>`;
  const blitz=(x,y,s,r,c)=>`<path transform="translate(${x} ${y}) rotate(${r}) scale(${s})" d="M10 -60 L-34 12 H-4 L-14 62 L36 -14 H4Z" fill="${c}"/>`;
  const ballon=(x,y,c,r)=>`<g transform="translate(${x} ${y}) rotate(${r})"><path d="M0 66 Q18 130 -4 200" stroke="#fff" stroke-width="6" fill="none"/><ellipse cx="0" cy="0" rx="56" ry="66" fill="${c}"/><path d="M-10 64 H10 L0 80Z" transform="translate(0 -6)" fill="${c}"/><ellipse cx="-18" cy="-24" rx="12" ry="18" fill="#fff" opacity=".4"/></g>`;
  return `${ballon(80,120,'#D81F4C',-8)}${ballon(1000,110,'#F6A620',8)}
  ${box(130,520,1.05,-6)}${box(950,520,1.05,6)}
  ${kind(540,o)}
  ${arm('M446 550 Q330 520 384 370','#A83B76',66)}${arm('M634 550 Q750 520 696 370','#A83B76',66)}${hand(398,328,hell.skin,34,46,8)}${hand(682,328,hell.skin,34,46,-8)}
  ${blitz(300,150,1.1,-24,'#FFE08A')}${blitz(790,150,1.1,24,'#FFE08A')}${blitz(286,330,.75,-60,'#fff')}${blitz(796,330,.75,60,'#fff')}
  ${note(200,250,1.1,-10,'#fff')}${note(880,270,1.1,10,'#fff')}${note(440,60,.8,-14,'#fff')}${note(650,70,.8,14,'#fff')}
  ${teddy(540,625,.72,0)}`}},
};
