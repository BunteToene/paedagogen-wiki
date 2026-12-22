// Szenen für die Cover 23.–27.12.2026
const {kind,strahl,knuell,fenster,uhr,head,at,teddy,arm,hand,torso,neck,gross,paket,note,stern,SK}=require('./figuren.js');
const {hell,mittel,braun,dunkel}=SK;
module.exports={
'2026-12-23-5-minuten-idee-warten-bescherung':{text:'Kinder warten auf die BESCHERUNG?',acc:'#D81F4C',
 art:()=>{const o={...hell,hair:'#E8C26A',browC:'#B98F35',style:'curly',mood:'happy',top:'#72B52B',top2:'#5E9A22',gaze:16,gazeY:-3,r:7};
  return `${uhr(470,120,84,4,55)}
  <rect x="640" y="60" width="350" height="850" rx="10" fill="#7A4A2E"/><rect x="668" y="88" width="294" height="822" fill="#FFE59A"/>
  <path d="M668 88 L900 124 V910 H668Z" fill="#A5673F"/><path d="M704 150 L864 172 V380 L704 376Z" fill="#925833"/><path d="M704 450 L864 452 V760 H704Z" fill="#925833"/>
  <circle cx="784" cy="262" r="66" fill="none" stroke="#3F8F3A" stroke-width="34"/><g fill="#F2506F"><circle cx="784" cy="194" r="11"/><circle cx="848" cy="250" r="11"/><circle cx="722" cy="246" r="11"/><circle cx="826" cy="314" r="11"/></g><path d="M784 330 q-52 -26 -46 14 q14 22 46 -8 q32 30 46 8 q6 -40 -46 -14Z" fill="#D81F4C"/>
  <circle cx="862" cy="430" r="17" fill="#FFD25E"/>
  ${stern(1016,170,.9)}${stern(1030,330,.6)}${stern(1010,480,.75)}
  ${paket(560,650,170,130,'#00A3C4','#FFE08A')}
  ${kind(270,o,teddy(292,640,.8,-4)+arm('M172 560 Q140 700 236 706','#65A524',62)+hand(254,704,hell.skin)+arm('M366 540 Q450 520 500 440','#65A524',62)+hand(512,418,hell.skin,34,36,20))}`}},
'2026-12-23-5-minuten-idee-geschenkpapier':{text:'Liebt dein Kind das PAPIER mehr?',acc:'#00A3C4',
 art:()=>{const o={...hell,hair:'#8A3B1E',style:'pigtails',mood:'happy',top:'#F2B84B',top2:'#E39E2E'};
  return `${knuell(300,60,.8,'#D81F4C','#A8163A',20)}${knuell(790,40,.85,'#72B52B','#568C1E',-15)}${knuell(545,-10,.6,'#F6A620','#C98210',40)}${knuell(150,190,.6,'#C94B8F','#9C3570',10)}${knuell(945,200,.62,'#F6A620','#C98210',-30)}
  ${kind(540,{...o,r:-3},arm('M446 530 Q340 500 318 380',o.top,66)+arm('M634 530 Q740 500 762 380',o.top,66)+hand(316,344,hell.skin,40,40)+hand(764,344,hell.skin,40,40))}
  <path d="M300 352 Q420 60 540 100 Q660 140 780 352 L752 372 Q650 210 540 172 Q430 150 336 372Z" fill="#D81F4C"/><g fill="#FFE08A">${[[352,296],[392,222],[446,156],[512,132],[580,152],[640,196],[694,252],[740,318]].map(([x,y])=>`<circle cx="${x}" cy="${y}" r="10"/>`).join('')}</g>${hand(316,344,hell.skin,40,40)}${hand(764,344,hell.skin,40,40)}
  ${teddy(150,520,.85,-8)}
  <path d="M96 452 L126 372 L186 440 Q140 428 96 452Z" fill="#D81F4C"/><circle cx="126" cy="368" r="12" fill="#fff"/>
  <g transform="translate(925 632)"><path d="M-110 0 L-96 -112 H96 L110 0Z" fill="#C98A52"/><path d="M-96 -112 L-140 -160 L-20 -150 L0 -112Z" fill="#DDA36C"/><path d="M96 -112 L140 -160 L20 -150 L0 -112Z" fill="#DDA36C"/><g transform="translate(0 -128) rotate(-10)"><path d="M-74 0 V-40 H-36 L-14 -80 H40 L58 -40 H78 V0Z" fill="#D81F4C"/><path d="M-20 -44 L-4 -70 H8 V-44ZM18 -70 H34 L46 -44 H18Z" fill="#DDF3FA"/><circle cx="-40" cy="0" r="18" fill="#1B2550"/><circle cx="44" cy="0" r="18" fill="#1B2550"/></g><path d="M-96 -112 H96 L110 0 H-110Z" fill="#C98A52"/></g>
  ${knuell(330,640,1.35,'#D81F4C','#A8163A',8)}${knuell(480,690,1.3,'#F6A620','#C98210',-12)}${knuell(640,660,1.4,'#72B52B','#568C1E',30)}${knuell(770,720,1.2,'#C94B8F','#9C3570',0)}${knuell(200,740,1.3,'#72B52B','#568C1E',50)}${knuell(560,790,1.5,'#D81F4C','#A8163A',-30)}${knuell(370,800,1.4,'#C94B8F','#9C3570',14)}${knuell(740,830,1.4,'#F6A620','#C98210',50)}`}},
'2026-12-24-wiki-wort-dankbarkeit':{text:'Muss dein Kind DANKE sagen?',acc:'#F6A620',
 art:()=>{const o={...dunkel,hair:'#2E2320',style:'short',mood:'doubt',top:'#D81F4C',top2:'#B5183F',gaze:-13,gazeY:9,r:-8};
  return `${torso(850,392,400,540,'#3E6FA8','#3E6FA8')}<path d="M806 398 L850 470 L894 398Z" fill="#fff"/>${neck(850,350,dunkel.sh)}
  ${gross(846,222,-5,{...dunkel,hair:'#E3E5EA',browC:'#C9CDD6',style:'short',mood:'happy',bart:1,gaze:-14,gazeY:4},.86)}
  ${kind(236,o,teddy(222,640,.8,-6)+arm('M136 560 Q104 700 190 706','#C21A44',62)+arm('M332 555 Q360 700 262 712','#C21A44',62)+hand(206,704,dunkel.skin)+hand(254,712,dunkel.skin))}
  ${paket(545,626,210,150,'#72B52B','#fff',-3)}
  ${arm('M690 520 Q650 640 640 620','#345F92',74)}${arm('M1010 530 Q960 740 672 640','#4C80BC',80)}${hand(640,604,dunkel.skin,42,36,20)}${hand(652,652,dunkel.skin,42,36,10)}`}},
'2026-12-24-wiki-wort-magisches-denken':{text:'Glaubt dein Kind ans CHRISTKIND?',acc:'#F6A620',
 art:()=>{const o={...mittel,hair:'#1E1A1A',style:'curly',mood:'wow',top:'#7FA7D9',top2:'#6A92C6',punkte:1,gaze:16,gazeY:-9,r:9};
  return `${fenster(520,20,430,500,`<g fill="#fff"><circle cx="570" cy="70" r="6"/><circle cx="640" cy="180" r="5"/><circle cx="900" cy="100" r="6"/><circle cx="870" cy="330" r="6"/><circle cx="600" cy="420" r="6"/><circle cx="780" cy="460" r="5"/><circle cx="560" cy="300" r="5"/></g><path d="M520 480 Q640 420 760 470 T950 450 V520 H520Z" fill="#E8EEF8"/><path d="M548 380 Q680 330 800 170" stroke="#FFD25E" stroke-width="13" stroke-linecap="round" stroke-dasharray="2 27" fill="none"/>`)}
  ${stern(820,140,1.9,'#FFD25E',10)}${stern(640,320,.6,'#FFD25E')}${stern(735,235,.7,'#FFD25E')}
  <g transform="translate(-30 0)"><g fill="#3F8F3A"><path d="M985 330 L905 480 H1065Z"/><path d="M985 420 L885 590 H1085Z"/></g><rect x="965" y="590" width="40" height="60" fill="#7A4A2E"/><g fill="#D81F4C"><circle cx="960" cy="450" r="12"/><circle cx="1010" cy="540" r="12"/></g><g fill="#FFD25E"><circle cx="940" cy="550" r="12"/><circle cx="1000" cy="420" r="10"/></g>${stern(985,322,1)}</g>
  ${kind(280,o,teddy(262,650,.8,-6)+arm('M182 560 Q150 700 232 712','#6F98CC',62)+hand(246,710,mittel.skin)+arm('M376 545 Q450 540 494 470','#6F98CC',62)+hand(504,448,mittel.skin,34,36,20))}`}},
'2026-12-25-alltags-tipp-spielzeug-rotation':{text:'Kind spielt mit NICHTS lange?',acc:'#72B52B',
 art:()=>{const o={...braun,hair:'#3B2A20',style:'pigtails',mood:'bored',top:'#C94B8F',top2:'#A83C76',gaze:0,gazeY:4,r:6,dx:6,dy:14};
  const klotz=(x,y,c,r,l='')=>`<g transform="translate(${x} ${y}) rotate(${r})"><rect x="-46" y="-46" width="92" height="92" rx="12" fill="${c}"/><rect x="-32" y="-32" width="64" height="64" rx="8" fill="#fff" opacity=".28"/></g>`;
  return `${kind(540,o)}
  <g transform="translate(0 -62)">${teddy(200,430,1,-14)}
  <g><circle cx="880" cy="500" r="104" fill="#fff"/><path d="M880 396 A104 104 0 0 1 984 500 L880 500Z" fill="#D81F4C"/><path d="M880 604 A104 104 0 0 1 776 500 L880 500Z" fill="#00A3C4"/><path d="M984 500 A104 104 0 0 1 880 604 L880 500Z" fill="#F6A620"/><circle cx="880" cy="500" r="20" fill="#fff"/></g>
  <g transform="translate(330 660)"><rect x="-92" y="-88" width="184" height="100" fill="#D81F4C"/><path d="M-92 -80 L-46 6 L0 -80 L46 6 L92 -80" stroke="#FFE08A" stroke-width="9" fill="none"/><ellipse cx="0" cy="-88" rx="98" ry="28" fill="#F4F1EA"/><path d="M-20 -100 L70 -170M10 -96 L110 -138" stroke="#A5673F" stroke-width="13" stroke-linecap="round"/></g>
  ${klotz(740,640,'#F6A620',-8)}${klotz(838,668,'#C94B8F',12)}${klotz(786,554,'#00A3C4',20)}
  <g transform="translate(545 706)"><path d="M-120 0 V-52 H-60 L-30 -108 H60 L92 -52 H124 V0Z" fill="#00A3C4"/><path d="M-36 -56 L-14 -94 H14 V-56ZM28 -94 H52 L74 -56 H28Z" fill="#DDF3FA"/><circle cx="-66" cy="4" r="30" fill="#1B2550"/><circle cx="72" cy="4" r="30" fill="#1B2550"/><circle cx="-66" cy="4" r="12" fill="#fff"/><circle cx="72" cy="4" r="12" fill="#fff"/></g>
  ${klotz(130,690,'#00A3C4',14)}${klotz(970,690,'#72B52B',-10)}${klotz(220,790,'#F6A620',-14)}${klotz(420,810,'#C94B8F',8)}${klotz(700,810,'#D81F4C',-6)}${klotz(870,800,'#00A3C4',18)}</g><g>${klotz(300,850,'#00A3C4',10)}${klotz(560,860,'#72B52B',-12)}${klotz(960,810,'#D81F4C',8)}</g>`}},
'2026-12-25-freitagsfrage-bescherung':{text:'Darf dein Kind alles auf EINMAL auspacken?',acc:'#D81F4C',
 art:()=>{const o={...hell,hair:'#6B4226',style:'short',mood:'happy',top:'#00A3C4',top2:'#008CA8',gaze:15,r:-9,dx:-14};
  return `${kind(300,o)}
  ${paket(640,330,190,120,'#C94B8F','#FFE08A',7)}${paket(610,470,250,130,'#F6A620','#fff',-4)}${paket(625,620,300,150,'#72B52B','#FFE08A',2)}
  ${teddy(690,70,.62,10)}
  ${arm('M392 540 Q520 640 700 600','#0095B4',68)}${hand(724,592,hell.skin,40,36,-10)}${arm('M204 560 Q250 760 520 676','#0AB0D2',68)}${hand(544,666,hell.skin,40,36,-10)}
  ${paket(910,690,190,150,'#00A3C4','#fff',4)}${paket(140,790,190,130,'#F6A620','#D81F4C',-4)}${paket(790,840,220,130,'#C94B8F','#fff',0)}
  ${strahl('M820 180 L856 150M846 250 L894 244M806 116 L824 74')}`}},
'2026-12-26-musik-idee-immer-dasselbe-lied':{text:'Will dein Kind immer DASSELBE Lied?',acc:'#C94B8F',
 art:()=>{const o={...dunkel,hair:'#5C3A21',style:'curly',mood:'sing',top:'#F2B84B',top2:'#E39E2E',r:-7,zu:1};const p={...dunkel};
  return `${torso(860,330,350,600,'#F4F1EA','#F4F1EA')}${neck(860,296,p.sh)}
  ${gross(860,180,5,{...p,hair:'#2A1C14',style:'short',mood:'autsch'},.9)}
  ${arm('M716 440 Q640 330 722 218','#E4DFD2',70)}${arm('M1008 440 Q1072 330 1000 218','#E4DFD2',70)}${hand(736,190,p.skin,32,44,10)}${hand(984,194,p.skin,32,44,-10)}
  ${kind(290,o,arm('M196 545 Q90 520 78 420',o.top,66)+hand(76,386,dunkel.skin,38,40)+arm('M384 545 Q480 540 506 450',o.top,66)+hand(514,416,dunkel.skin,38,40))}
  ${note(480,250,1.25,8,'#fff')}${note(600,130,1,-10,'#FFE08A')}${note(100,150,1.1,-12,'#FFE08A')}${note(610,330,.8,12,'#fff')}
  <g transform="translate(590 640)"><rect x="-115" y="-140" width="230" height="150" rx="26" fill="#00A3C4"/><path d="M-70 -140 Q-70 -196 0 -196 Q70 -196 70 -140" fill="none" stroke="#008CA8" stroke-width="18"/><circle cx="-52" cy="-62" r="42" fill="#1B2550"/><circle cx="-52" cy="-62" r="17" fill="#7FD3E6"/><circle cx="56" cy="-62" r="42" fill="#1B2550"/><circle cx="56" cy="-62" r="17" fill="#7FD3E6"/></g>
  ${teddy(735,585,.62,12)}`}},
'2026-12-26-musik-idee-schlaflied-schief':{text:'Singst du deinem Kind SCHIEF vor?',acc:'#F5A623',
 back:`<g fill="#fff" opacity=".28"><circle cx="230" cy="190" r="0"/></g>`,
 art:()=>{const o={...hell,hair:'#1E1A1A',style:'pigtails',mood:'happy',gaze:14,gazeY:-5,top:'#7FA7D9',top2:'#6A92C6',punkte:1};
  return `<path d="M20 910 V250 Q20 190 80 190 H420 Q480 190 480 250 V910Z" fill="#A5673F"/><path d="M58 910 V270 Q58 230 98 230 H402 Q442 230 442 270 V910Z" fill="#C98A52"/>
  <rect x="70" y="270" width="370" height="270" rx="60" fill="#fff"/>
  ${torso(850,322,360,600,'#72B52B','#72B52B')}${neck(846,290,hell.sh)}
  ${gross(836,172,-9,{...hell,hair:'#5A3A22',style:'lang',mood:'sing',gaze:-14,gazeY:5},.9)}
  ${kind(256,{...o,r:-5},teddy(330,610,.72,10))}
  <path d="M-10 640 Q120 580 300 610 Q520 580 700 640 V920 H-10Z" fill="#4A5AA8"/><path d="M-10 640 Q120 580 300 610 Q520 580 700 640 V690 Q520 630 300 660 Q120 630 -10 690Z" fill="#fff"/>
  ${hand(200,612,hell.skin,38,32)}
  ${arm('M1000 450 Q960 640 610 590','#5E9A22',76)}${hand(580,588,hell.skin,42,34)}
  ${note(560,300,1.25,-24)}${note(640,130,.95,22,'#fff')}${note(530,90,1.1,-38,'#fff')}${note(620,420,.8,34,'#fff')}`}},
'2026-12-27-mythos-wutanfall-verwoehnt':{text:'Sind Kinder mit WUTANFALL verwöhnt?',acc:'#D81F4C',
 back:`<g fill="#000" opacity=".16"><rect x="60" y="222" width="960" height="18"/><rect x="60" y="420" width="960" height="18"/></g><g opacity=".24" fill="#fff"><rect x="560" y="330" width="70" height="90" rx="8"/><rect x="600" y="128" width="64" height="94" rx="8"/><rect x="170" y="128" width="70" height="94" rx="8"/><rect x="250" y="148" width="60" height="74" rx="8"/><rect x="190" y="330" width="80" height="90" rx="8"/><rect x="120" y="346" width="60" height="74" rx="8"/></g>`,
 art:()=>{const D={skin:'#A8714A',sh:'#8E5B39'};return `
  <ellipse cx="540" cy="668" rx="500" ry="42" fill="#000" opacity=".2"/>
  <path d="M770 655 Q750 560 860 545 L1010 545 Q1075 560 1060 655Z" fill="#3E5C9A"/><path d="M770 655 Q756 590 850 588 L940 655Z" fill="#4A6AAC"/>
  ${torso(900,232,310,376,'#F4F1EA','#F4F1EA')}${neck(888,196,D.sh)}
  ${gross(878,92,-6,{...D,hair:'#2A1C14',style:'lang',mood:'doubt',gaze:-16,gazeY:9})}
  ${arm('M1012 350 Q985 560 770 462','#E4DFD2',70)}${hand(738,450,D.skin,42,36,30)}
  ${teddy(672,612,.62,72)}
  <g transform="translate(-170 0)">${arm('M410 585 Q300 560 330 640','#4A5AA8',88)}${arm('M610 585 Q730 556 704 640','#4A5AA8',88)}
  <ellipse cx="322" cy="650" rx="62" ry="36" fill="#fff"/><ellipse cx="712" cy="650" rx="62" ry="36" fill="#fff"/>
  ${torso(510,372,270,280,'#72B52B','#5E9A20')}${neck(510,350,hell.sh)}
  ${arm('M400 455 Q290 420 272 300','#72B52B',66)}${arm('M620 455 Q730 420 748 300','#72B52B',66)}${hand(268,262,hell.skin,42,42)}${hand(752,262,hell.skin,42,42)}
  <path d="M254 246 v26M270 242 v28M738 246 v26M754 242 v28" stroke="${hell.sh}" stroke-width="6" stroke-linecap="round"/>
  ${at(510,215,1,0,head({...hell,hair:'#E0A83C',browC:'#B9822A',mood:'cry',tears:1}))}${strahl('M318 96 L282 62M352 52 L330 12M702 96 L738 62M668 52 L690 12')}</g>`}},
'2026-12-27-mythos-spaet-ins-bett':{text:'Spät ins Bett, Kind schläft LÄNGER?',acc:'#00A3C4',
 art:()=>{const o={...mittel,hair:'#3B2A20',style:'curly',mood:'happy',top:'#7FA7D9',top2:'#6A92C6',punkte:1,gaze:14,gazeY:5,r:6};
  return `${fenster(430,10,230,250,`<rect x="430" y="10" width="230" height="250" fill="#FFD9A0"/><circle cx="545" cy="200" r="58" fill="#F6A620"/><path d="M430 215 Q545 180 660 215 V260 H430Z" fill="#8FBF5A"/>`)}
  ${uhr(140,70,74,6,0)}
  <path d="M640 910 V230 Q640 180 700 180 H1100 V910Z" fill="#A5673F"/><rect x="690" y="250" width="380" height="250" rx="60" fill="#fff"/>
  ${gross(872,395,14,{...mittel,hair:'#2A1C14',style:'short',mood:'sleep',bart:1},.9)}
  ${kind(290,o,teddy(250,640,.8,-8)+arm('M192 560 Q150 700 222 706','#6F98CC',62)+hand(240,704,mittel.skin))}
  <path d="M470 600 Q640 500 800 540 Q960 520 1090 560 V920 H470Z" fill="#C94B8F"/><path d="M470 600 Q640 500 800 540 Q960 520 1090 560 V612 Q960 570 800 592 Q640 556 470 660Z" fill="#fff"/>
  ${arm('M386 545 Q470 610 560 596','#6F98CC',62)}${hand(584,592,mittel.skin,38,34)}
  <g fill="#fff" font-family="O" font-weight="700"><text x="985" y="150" font-size="86">Z</text><text x="920" y="196" font-size="58">z</text></g>`}},
};
