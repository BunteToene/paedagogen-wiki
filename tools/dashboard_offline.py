#!/usr/bin/env python3
"""Baut eine Offline-Kopie des Zahlen-Dashboards (eine HTML-Datei, läuft ohne Internet).
Aufruf: python3 tools/dashboard_offline.py <export/data/log> <index.html der Dashboard-Seite> <d3.min.js> <ziel.html> "<Stand-Text>"
- export: ArtifactData-Export mit posts/ followers/ learnings/ seiten/
- index.html: Seitenquelle aus dem Dashboard-Store (files/index.html, Feld text)
- d3.min.js: d3 v7 (z. B. aus `npm pack d3@7.9.0`)
Ein kleiner Ersatz für das `dash`-Objekt des Dashboards rechnet die Kennzahlen im Browser.
"""
import json, glob, os, sys
S, PAGE, D3, OUT, STAND = sys.argv[1:6]
def L(c):
    out = []
    for f in sorted(glob.glob(f"{S}/{c}/*.json")):
        d = json.load(open(f)); d["id"] = os.path.basename(f)[:-5]; out.append(d)
    return out
data = {c: L(c) for c in ("posts", "followers", "learnings", "seiten")}
page = open(PAGE).read()
css, rest = page.split("<style>", 1)[1].split("</style>", 1)
html_part, script = rest.split("<script>", 1)
script = script.rsplit("</script>", 1)[0]
tokens = """
:root{--color-fg:#1d2433;--color-fg-muted:#5f6675;--color-bg:#ffffff;--color-panel:#f6f5f1;--color-border-line:#e3e1da;--color-ok:#2f8a57;--color-warn:#c27a12;--color-bad:#c0392b;
--font-anthropic-sans:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;--font-anthropic-serif:Georgia,"Times New Roman",serif;
--cds-font-size-caption:13px;--cds-font-size-body:15px;--cds-font-size-heading:18px;--cds-font-size-title:30px;--cds-font-weight-medium:600;
--cds-gap-xs:4px;--cds-gap-sm:8px;--cds-gap-md:12px;--cds-gap-lg:20px;--cds-gap-xl:32px;--cds-pad-sm:6px;--cds-pad-md:10px;--cds-pad-lg:16px;--cds-radius:10px;
--cds-chart-muted:#d9d6cc;--cds-chart-grid:#eceae4;--cds-chart-axis:#c9c6bd;--cds-chart-reference:#1d2433;--cds-text-secondary:#5f6675;
--cds-surface-popover:#ffffff;--cds-border:#e3e1da;--cds-shadow-popover:0 4px 16px rgba(0,0,0,.12);
--c0:#2a5bd7;--c1:#1aa39a;--c2:#e0533d;--c3:#8e5bd6;--c4:#c98a12}
@media (prefers-color-scheme: dark){:root{--color-fg:#ecebe6;--color-fg-muted:#a6a59f;--color-bg:#1b1c1f;--color-panel:#25262a;--color-border-line:#3a3b40;
--cds-chart-muted:#4a4b52;--cds-chart-grid:#33343a;--cds-chart-axis:#55565d;--cds-chart-reference:#ecebe6;--cds-text-secondary:#a6a59f;--cds-surface-popover:#2c2d31;--cds-border:#3a3b40;
--c0:#6f95ff;--c1:#3cc3b8;--c2:#ff7a63;--c3:#b28cff;--c4:#e3a93a}}
body{margin:0;background:var(--color-bg);color:var(--color-fg);font-family:var(--font-anthropic-sans);font-size:var(--cds-font-size-body)}
.wrap{max-width:1100px;margin:0 auto;padding:24px 16px 48px}
.stand{color:var(--color-fg-muted);font-size:13px;margin-top:24px}
@media print{.tip{display:none!important} .pw section,.pw .card{break-inside:avoid}}
"""
shim = """
(function(){
const DATA=%s;
const calcs={}, draws={}, onData=[];
function data(id){
  if(DATA[id]) return {status:'ok',data:DATA[id],refreshing:false,truncated:false};
  if(id in calcs){const c=calcs[id];return {status:'ok',data:c.fn(...c.inputs.map(i=>data(i).data))};}
  return {status:'missing',data:[]};
}
function runAll(){
  onData.forEach(f=>f());
  Object.entries(draws).forEach(([name,d])=>{
    document.querySelectorAll('[data-draw="'+name+'"]').forEach(el=>{
      if(typeof d==='function'){d(el);return;}
      if(!el.__made){el.replaceChildren();el.__made=d.mount?d.mount(el):undefined;}
      d.update(el,el.__made);
    });
  });
}
window.dash={colors:['var(--c0)','var(--c1)','var(--c2)','var(--c3)','var(--c4)'],data,calc:(id,o)=>{calcs[id]=o;},loader:()=>{},
  draw:(name,f)=>{draws[name]=f;},onData:(f)=>{onData.push(f);},params:()=>({}),setParams:()=>{},resetParams:()=>{},setLink:()=>{},refresh:()=>{}};
window.__pwRun=runAll;
let t;window.addEventListener('resize',()=>{clearTimeout(t);t=setTimeout(runAll,150);});
})();
""" % json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
out = f"""<!doctype html>
<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Pädagogen-Wiki Zahlen</title>
<style>{tokens}{css}</style></head>
<body><div class="wrap">{html_part}<p class="stand">Stand der Zahlen: {STAND}. Offline-Kopie des Dashboards, aktualisiert sich nicht von selbst.</p></div>
<script>{open(D3).read()}</script>
<script>{shim}</script>
<script>{script}</script>
<script>window.__pwRun();</script>
</body></html>"""
open(OUT, "w").write(out)
print(OUT, len(out))
