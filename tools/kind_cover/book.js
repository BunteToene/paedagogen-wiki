// Eigene Kinderbuch-Illustration (Claude, 16.12.2026, frei nutzbar, keine Vorlage, keine Fotos/KI).
// Eigene Kinderbuch-Illustration (Claude, 0 €, keine Vorlage): Kind mit echten Kinderproportionen
exports.child=(o={})=>{
const skin=o.skin||'#F4C9A8', skinSh=o.skinSh||'#E3AE8C', hair=o.hair||'#7A4A2A', top=o.top||'#F2B84B', top2=o.top2||'#E39E2E';
const mood=o.mood||'happy';
const brows= mood==='worried'
 ? `<path d="M222 262 Q245 250 266 258" /><path d="M334 258 Q355 250 378 262"/>`
 : `<path d="M222 258 Q245 248 266 255"/><path d="M334 255 Q355 248 378 258"/>`;
const mouth= mood==='worried' ? `<path d="M278 372 Q300 360 322 372" stroke="#8A3B32" stroke-width="7" fill="none" stroke-linecap="round"/>`
 : mood==='shy' ? `<path d="M280 366 Q300 378 320 366" stroke="#8A3B32" stroke-width="7" fill="none" stroke-linecap="round"/>`
 : `<path d="M272 360 Q300 392 328 360 Z" fill="#8A3B32"/><path d="M284 376 Q300 386 316 376" fill="#E98B8B"/>`;
const hairBack = o.style==='pigtails'
 ? `<ellipse cx="130" cy="330" rx="42" ry="70" fill="${hair}" transform="rotate(20 130 330)"/><ellipse cx="470" cy="330" rx="42" ry="70" fill="${hair}" transform="rotate(-20 470 330)"/><circle cx="160" cy="275" r="14" fill="#E8607A"/><circle cx="440" cy="275" r="14" fill="#E8607A"/>`
 : o.style==='curly' ? `<g fill="${hair}">${[[175,200],[215,160],[265,140],[320,140],[370,160],[410,200],[430,250],[165,250]].map(([x,y])=>`<circle cx="${x}" cy="${y}" r="52"/>`).join('')}</g>` : '';
const fringe = o.style==='curly' ? '' : `<path d="M150 285 Q150 150 300 140 Q450 150 450 285 Q430 225 380 215 Q350 245 300 232 Q250 248 225 215 Q170 225 150 285 Z" fill="${hair}"/>`;
const pj = o.pyjama ? `<g stroke="#ffffff" stroke-width="6" opacity=".55" fill="none"><circle cx="220" cy="560" r="10"/><circle cx="380" cy="600" r="10"/><circle cx="300" cy="660" r="10"/><circle cx="250" cy="650" r="6"/><circle cx="360" cy="530" r="6"/></g>`
 : `<g stroke="${top2}" stroke-width="16" opacity=".8"><path d="M140 560 H460"/><path d="M130 620 H470"/><path d="M125 680 H475"/></g>`;
const teddy = o.teddy ? `<g transform="translate(300 600)">
 <circle cx="-58" cy="-78" r="26" fill="#A8693F"/><circle cx="58" cy="-78" r="26" fill="#A8693F"/><circle cx="-58" cy="-78" r="13" fill="#D9A273"/><circle cx="58" cy="-78" r="13" fill="#D9A273"/>
 <ellipse cx="0" cy="-30" rx="72" ry="62" fill="#B97A4B"/><ellipse cx="0" cy="-10" rx="30" ry="22" fill="#E2B184"/>
 <circle cx="-26" cy="-42" r="7" fill="#3A2416"/><circle cx="26" cy="-42" r="7" fill="#3A2416"/><ellipse cx="0" cy="-18" rx="9" ry="6" fill="#3A2416"/>
 <ellipse cx="0" cy="80" rx="88" ry="78" fill="#B97A4B"/></g>
 <ellipse cx="200" cy="640" rx="40" ry="34" fill="${skin}"/><ellipse cx="400" cy="640" rx="40" ry="34" fill="${skin}"/>` : '';
return `<svg viewBox="0 0 600 720" xmlns="http://www.w3.org/2000/svg">
${hairBack}
<path d="M95 720 Q95 470 300 455 Q505 470 505 720 Z" fill="${o.pyjama?'#7FA7D9':top}"/>${pj}
<path d="M250 455 Q300 490 350 455 L350 470 Q300 505 250 470 Z" fill="${o.pyjama?'#6A92C6':top2}"/>
<rect x="268" y="400" width="64" height="70" rx="28" fill="${skinSh}"/>
<ellipse cx="152" cy="305" rx="26" ry="32" fill="${skinSh}"/><ellipse cx="448" cy="305" rx="26" ry="32" fill="${skinSh}"/>
<ellipse cx="300" cy="295" rx="152" ry="150" fill="${skin}"/>
${fringe}
<g stroke="${hair}" stroke-width="8" fill="none" stroke-linecap="round">${brows}</g>
<ellipse cx="245" cy="305" rx="15" ry="19" fill="#2E2A3A"/><ellipse cx="355" cy="305" rx="15" ry="19" fill="#2E2A3A"/>
<circle cx="250" cy="298" r="5.5" fill="#fff"/><circle cx="360" cy="298" r="5.5" fill="#fff"/>
<ellipse cx="205" cy="350" rx="26" ry="16" fill="#F08A8A" opacity=".45"/><ellipse cx="395" cy="350" rx="26" ry="16" fill="#F08A8A" opacity=".45"/>
<path d="M292 335 Q300 343 308 335" stroke="${skinSh}" stroke-width="6" fill="none" stroke-linecap="round"/>
${mouth}
${teddy}
</svg>`;};
