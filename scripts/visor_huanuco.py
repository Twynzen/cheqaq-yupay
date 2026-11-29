"""Visor lado a lado: el modelo de Huánuco con su texto de 1549 y quipus del corpus con los mismos rasgos y motivos.
Genera un HTML autónomo. CONTIENE VALORES DEL CORPUS: se escribe en reports/private/ y no se publica.
uso: python -I scripts/visor_huanuco.py DB MODELO.csv QU [QU ...] [--out reports/private/visor.html]
"""
import argparse, csv, json, pathlib, sqlite3, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))
import numpy as np  # noqa: E402
from quipu.data import load_fichas  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("db"); ap.add_argument("modelo"); ap.add_argument("qu", nargs="+")
ap.add_argument("--out", default="reports/private/visor.html")
a = ap.parse_args()
c = sqlite3.connect(f"file:{a.db}?mode=ro", uri=True)
cat = {k: (r, g, b) for k, r, g, b in c.execute("select codigo, r, g, b from catalogo_colores")}
scale = 255 if max(max(v) for v in cat.values()) <= 1.0 else 1
proc = dict(c.execute("select codigo_qu, procedencia from quipus"))


def parts(code):
    return [p for p in code.replace("-", ":").replace("%", ":").split(":") if p in cat]


def rgb(code, k=0):
    p = parts(code)
    return "rgb(%d,%d,%d)" % tuple(int(round(x * scale)) for x in cat[p[k]]) if len(p) > k else ""


# Servicios según el protocolo de Alejo Rojas sobre la visita de 1549 (modelo público del reto).
SERV = ["Albañiles", "Agricultores", "Yanaconas de Huayna Cápac", "Yanaconas de Túpac Inca Yupanqui",
        "Mitmas a Chachapoyas", "Mitmas a Quito", "Mineros de oro", "Mineros de plata", "Recolectores de plumas",
        "Recolectores de miel", "Tejedores", "Tintoreros", "Guardas de ganado", "Guardas de maíz", "Guardas de ají",
        "Guardas de sal", "Guardas de coca", "Cazadores de venados", "Zapateros", "Carpinteros", "Alfareros",
        "Servicios de tambo y otros", "Servicios de tambo y otros", "Servicios de tambo y otros",
        "Soldados y hamaqueros", "Agricultores y otros servicios locales"]
G = [(1, 2), (3, 6), (7, 12), (13, 21), (22, 24), (25, 25), (26, 26)]
rows = [r for r in csv.DictReader(open(a.modelo, encoding="utf-8-sig")) if "." not in r["cuerda"]]
data = [{"qu": "Modelo de Huánuco", "proc": "visita de 1549, reconstrucción de Alejo Rojas", "modelo": True,
         "v": [int(r["valor"]) for r in rows], "c": [rgb(r["color_ascher"]) for r in rows],
         "c2": [rgb(r["color_ascher"], 1) for r in rows], "cc": [r["color_ascher"] for r in rows],
         "g": [next(i for i, (lo, hi) in enumerate(G) if lo <= int(r["cuerda"]) <= hi) for r in rows], "s": SERV}]
fichas = load_fichas(a.db)
for qu in a.qu:
    fs = [f for f in fichas if f.qu == qu]
    if not fs:
        sys.exit(f"no existe {qu}")
    f = max(fs, key=lambda x: x.n_known)
    gid = {}
    data.append({"qu": f.qu, "proc": proc.get(f.qu) or "sin procedencia", "modelo": False,
                 "v": [None if not np.isfinite(x) else int(x) for x in f.valor],
                 "c": [rgb(x) for x in f.color], "c2": [rgb(x, 1) for x in f.color], "cc": f.color.tolist(),
                 "g": [gid.setdefault(x, len(gid)) if x else -1 for x in f.grupo]})

HTML = r"""<!doctype html><html lang="es"><meta charset="utf-8"><title>Ch'eqaq Yupay — visor del modelo de Huánuco</title>
<style>
body{margin:0;background:#F6F0E4;color:#2A211C;font-family:'Segoe UI',Arial,sans-serif}
header{padding:18px 32px 4px}h1{font-family:Georgia,serif;font-size:28px;margin:0}
.sub{color:#5E5148;font-size:15px;margin-top:4px;max-width:1200px}
.bar{display:flex;gap:12px;align-items:center;padding:8px 32px;flex-wrap:wrap}
button,select{font-size:15px;padding:7px 14px;border:2px solid #2A211C;background:#F6F0E4;border-radius:6px;cursor:pointer}
button.p{background:#A8401F;border-color:#A8401F;color:#fff}
h2{font-family:Georgia,serif;font-size:20px;margin:10px 32px 2px}
.wrap{overflow-x:auto;background:#EBE2D0;margin:4px 32px;border-radius:8px}
.info{margin:2px 32px;font-size:14px;color:#5E5148;min-height:20px}
table{border-collapse:collapse;margin:8px 32px 24px;font-size:15px}
th,td{padding:6px 14px;border-bottom:1px solid #cfc4ae;text-align:right}th:first-child,td:first-child{text-align:left}
td.r{color:#A8401F;font-weight:700;font-family:Georgia,serif;font-size:20px}
.k{display:inline-block;width:26px;height:6px;border-radius:3px;vertical-align:middle;margin-right:6px}
.leg{font-size:14px;color:#5E5148;padding:2px 32px}
</style>
<header><h1>El modelo de Huánuco y un quipu del corpus, lado a lado</h1>
<div class="sub">Arriba, el único quipu del reto con texto: cada cuerda es un servicio de la visita de 1549. Abajo, un quipu arqueológico leído con la misma regla. Los corchetes marcan los tres motivos del modelo. Al barajar las cuerdas, los motivos desaparecen: por eso sabemos que no son casualidad.</div></header>
<div class="leg"><span class="k" style="background:#1F6FA8"></span>dos parejas (a a b b) &nbsp; <span class="k" style="background:#7A3FA0"></span>alternancia (a b a b) &nbsp; <span class="k" style="background:#2E7D4F"></span>cabeza e iguales (A b b b) &nbsp; · &nbsp; pase el cursor por una cuerda para ver su dato</div>
<h2>Modelo de Huánuco</h2><div class="wrap"><svg id="svg0" height="400"></svg></div><div class="info" id="info0"></div>
<div class="bar"><select id="sel"></select><button id="real">Ver el quipu real</button><button id="one">Barajar una vez</button><button class="p" id="many">Barajar 999 veces</button></div>
<h2 id="t1"></h2><div class="wrap"><svg id="svg1" height="400"></svg></div><div class="info" id="info1"></div>
<table><thead><tr><th>Rasgo o motivo</th><th>Modelo</th><th>Quipu real</th><th>Este barajado</th><th>Promedio por azar (<span id="nb">0</span>)</th></tr></thead><tbody id="tb"></tbody></table>
<script>
const D=__DATA__;const NAMES=['Valores repetidos','Subtotales redondos','Patrón de color','Dos parejas','Alternancia','Cabeza e iguales'];
const MC=['#1F6FA8','#7A3FA0','#2E7D4F'];let K=D[1],timer=null,acc=null,nb=0,cur=null;
const $=id=>document.getElementById(id);
function measure(K,ord){const v=ord.map(i=>K.v[i]),c=ord.map(i=>K.cc[i]),g=K.g,n=v.length;let rep=0,col=0,sub=0;const win=[[],[],[]];
 for(let i=0;i+1<n;i++){if(g[i]<0||g[i+1]<0)continue;
  if(g[i]===g[i+1]){if(v[i]!=null&&v[i]>0&&v[i]===v[i+1])rep++;if(c[i]&&c[i]===c[i+1])col++}
  else if(c[i]&&c[i+1]&&c[i]!==c[i+1])col++}
 const tot={},cnt={},bad={};for(let i=0;i<n;i++){if(g[i]<0)continue;cnt[g[i]]=(cnt[g[i]]||0)+1;if(v[i]==null)bad[g[i]]=1;else tot[g[i]]=(tot[g[i]]||0)+v[i]}
 for(const k in cnt)if(cnt[k]>=2&&!bad[k]&&tot[k]>0&&tot[k]%100===0)sub++;
 for(let i=0;i+3<n;i++){if(g[i]<0||g[i]!==g[i+1]||g[i]!==g[i+2]||g[i]!==g[i+3])continue;const a=v[i],b=v[i+1],x=v[i+2],y=v[i+3];
  if(!(a>0&&b>0&&x>0&&y>0))continue;
  if(a===b&&x===y&&a!==x)win[0].push(i);if(a===x&&b===y&&a!==b)win[1].push(i);if(a>b&&b===x&&x===y)win[2].push(i)}
 return{s:[rep,sub,col,win[0].length,win[1].length,win[2].length],win}}
function draw(K,ord,svgId,infoId){const S=$(svgId),g=K.g,n=ord.length,m=measure(K,ord);let x=34,out='';const xs=[];
 const step=n>120?13:n>60?18:44,mx=Math.max(...K.v.filter(z=>z!=null),1);
 for(let i=0;i<n;i++){if(i&&g[i]!==g[i-1])x+=step*0.9;xs.push(x);x+=step}
 out+=`<line x1="10" y1="34" x2="${x}" y2="34" stroke="#2A211C" stroke-width="6" stroke-linecap="round"/>`;
 const sw=Math.max(4,Math.min(11,step*0.3));
 for(let i=0;i<n;i++){const j=ord[i],val=K.v[j],len=val==null?24:36+210*Math.log(1+val)/Math.log(1+mx),y2=34+len;
  const tip=(K.s?`cuerda ${j+1}: ${K.s[j]} · `:`cuerda ${j+1} · `)+`valor ${val==null?'sin dato':val} · color ${K.cc[j]||'?'}`;
  out+=`<g data-tip="${tip}"><line x1="${xs[i]}" y1="34" x2="${xs[i]}" y2="${y2}" stroke="#2A211C" stroke-width="${sw+2.5}" stroke-linecap="round"/>`;
  out+=`<line x1="${xs[i]}" y1="34" x2="${xs[i]}" y2="${y2}" stroke="${K.c[j]||'#9a8f80'}" stroke-width="${sw}" stroke-linecap="round"/>`;
  if(K.c2[j])out+=`<line x1="${xs[i]}" y1="34" x2="${xs[i]}" y2="${y2}" stroke="${K.c2[j]}" stroke-width="${sw}" stroke-dasharray="8 9"/>`;
  out+=`</g>`;if(val!=null&&step>=18)out+=`<text x="${xs[i]}" y="${y2+16}" font-size="${step>30?14:10}" text-anchor="middle">${val}</text>`}
 m.win.forEach((w,t)=>w.forEach(i=>{const y=312+t*22;out+=`<path d="M${xs[i]-5} ${y-7} V${y} H${xs[i+3]+5} V${y-7}" fill="none" stroke="${MC[t]}" stroke-width="4"/>`}));
 S.setAttribute('width',x+30);S.innerHTML=out;
 S.querySelectorAll('g').forEach(e=>{e.onmouseenter=()=>$(infoId).textContent=e.dataset.tip});return m}
const id=n=>[...Array(n).keys()];
function shuf(n){const o=id(n);for(let i=n-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[o[i],o[j]]=[o[j],o[i]]}return o}
const M0=draw(D[0],id(D[0].v.length),'svg0','info0');let R=null;
function table(now){const f=x=>x.toFixed(1).replace('.',',');$('nb').textContent=nb;
 $('tb').innerHTML=NAMES.map((nm,i)=>`<tr><td>${i>2?`<span class="k" style="background:${MC[i-3]}"></span>`:''}${nm}</td><td>${M0.s[i]}</td><td class="r">${R.s[i]}</td><td>${now?now.s[i]:'–'}</td><td>${nb?f(acc[i]/nb):'–'}</td></tr>`).join('')}
function stop(){if(timer){clearInterval(timer);timer=null}}
function showReal(){stop();R=draw(K,id(K.v.length),'svg1','info1');table(null)}
function once(){const m=draw(K,shuf(K.v.length),'svg1','info1');m.s.forEach((x,i)=>acc[i]+=x);nb++;table(m)}
function load(i){stop();K=D[i];acc=[0,0,0,0,0,0];nb=0;$('t1').textContent=`${K.qu} · ${K.proc} · ${K.v.length} cuerdas colgantes`;showReal()}
D.slice(1).forEach((k,i)=>{const o=document.createElement('option');o.value=i+1;o.textContent=`${k.qu} · ${k.proc}`;$('sel').appendChild(o)});
$('sel').onchange=e=>load(+e.target.value);$('real').onclick=showReal;$('one').onclick=()=>{stop();once()};
$('many').onclick=()=>{stop();acc=[0,0,0,0,0,0];nb=0;let k=0;timer=setInterval(()=>{for(let q=0;q<(k<30?1:27);q++){if(k++>=999){stop();showRealKeep();break}once()}},45)};
function showRealKeep(){R=draw(K,id(K.v.length),'svg1','info1');table(null)}
load(1);
</script></html>"""
out = pathlib.Path(a.out); out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(HTML.replace("__DATA__", json.dumps(data, ensure_ascii=False)), encoding="utf-8")
print(f"escrito {out}: modelo + " + ", ".join(f"{d['qu']} ({len(d['v'])} cuerdas)" for d in data[1:]))
