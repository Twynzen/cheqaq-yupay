"""Demo visual: dibuja un quipu (valor, posición, color) y permite barajarlo en vivo para comparar sus sumas con el azar.
Genera un HTML autónomo. CONTIENE VALORES DEL CORPUS: se escribe en reports/private/ y no se publica.
uso: python -I scripts/demo_view.py DB QU [QU ...] [--out reports/private/demo.html]
"""
import argparse, json, pathlib, sqlite3, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))
import numpy as np  # noqa: E402
from quipu.data import load_fichas  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("db"); ap.add_argument("qu", nargs="+"); ap.add_argument("--out", default="reports/private/demo.html")
a = ap.parse_args()
c = sqlite3.connect(f"file:{a.db}?mode=ro", uri=True)
cat = {k: (r, g, b) for k, r, g, b in c.execute("select codigo, r, g, b from catalogo_colores")}
scale = 255 if max(max(v) for v in cat.values()) <= 1.0 else 1
proc = dict(c.execute("select codigo_qu, procedencia from quipus"))


def rgb(code):
    for part in code.replace("-", ":").replace("%", ":").split(":"):
        if part in cat:
            return "rgb(%d,%d,%d)" % tuple(int(round(x * scale)) for x in cat[part])
    return ""


data = []
for qu in a.qu:
    fs = [f for f in load_fichas(a.db) if f.qu == qu]
    if not fs:
        sys.exit(f"no existe {qu}")
    f = max(fs, key=lambda x: x.n_known)
    gid = {}
    data.append({"qu": f.qu, "kh": f.kh, "proc": proc.get(f.qu) or "sin procedencia",
                 "v": [None if not np.isfinite(x) else int(x) for x in f.valor],
                 "c": [rgb(x) for x in f.color], "cc": f.color.tolist(),
                 "g": [gid.setdefault(x, len(gid)) if x else -1 for x in f.grupo]})

HTML = r"""<!doctype html><html lang="es"><meta charset="utf-8"><title>Ch'eqaq Yupay — demo</title>
<style>
body{margin:0;background:#F6F0E4;color:#2A211C;font-family:'Segoe UI',Arial,sans-serif}
header{padding:20px 32px 8px}h1{font-family:Georgia,serif;font-size:30px;margin:0}
.sub{color:#5E5148;font-size:16px;margin-top:4px}
.bar{display:flex;gap:12px;align-items:center;padding:8px 32px;flex-wrap:wrap}
button,select{font-size:16px;padding:8px 16px;border:2px solid #2A211C;background:#F6F0E4;border-radius:6px;cursor:pointer}
button.p{background:#A8401F;border-color:#A8401F;color:#fff}
#wrap{overflow-x:auto;background:#EBE2D0;margin:8px 32px;border-radius:8px}
.stats{display:flex;gap:40px;padding:8px 32px 24px;align-items:flex-end;flex-wrap:wrap}
.n{font-family:Georgia,serif;font-size:64px;line-height:1;font-weight:600}.n.r{color:#A8401F}
.l{font-size:15px;color:#5E5148;max-width:230px}
.leg{font-size:14px;color:#5E5148;padding:0 32px}
canvas{background:#EBE2D0;border-radius:8px}
</style>
<header><h1>¿Suma o azar? Un quipu, barajado en vivo</h1>
<div class="sub" id="sub"></div></header>
<div class="bar"><select id="sel"></select><button id="real">Ver el quipu real</button>
<button id="one">Barajar una vez</button><button class="p" id="many">Barajar 999 veces</button></div>
<div id="wrap"><svg id="svg" height="430"></svg></div>
<div class="leg">Cada línea es una cuerda colgante, en su <b>posición</b> y con su <b>color</b>. El largo y el número son su <b>valor</b>. Los grupos van separados. En rojo: cuerdas cuyo valor es la suma exacta de 2 a 12 cuerdas vecinas.</div>
<div class="stats">
<div><div class="n r" id="nreal">0</div><div class="l">sumas en el quipu real</div></div>
<div><div class="n" id="nnow">–</div><div class="l">sumas en este barajado</div></div>
<div><div class="n" id="nmean">–</div><div class="l">promedio por azar (<span id="nb">0</span> barajados)</div></div>
<div><div class="n" id="pv">–</div><div class="l">barajados con tantas sumas como el real</div></div>
<div><canvas id="hist" width="420" height="120"></canvas><div class="l" style="max-width:420px">Sumas por barajado (gris) y quipu real (línea roja)</div></div>
</div>
<script>
const D=__DATA__;let K=D[0],cur,hist=[],timer=null;
const $=id=>document.getElementById(id);
function hits(v){const n=v.length,h=new Array(n).fill(false);
 for(let i=0;i<n;i++){if(v[i]==null)continue;
  for(const dir of[-1,1]){let s=0,nz=0;
   for(let L=1;L<=12;L++){const j=i+dir*L;if(j<0||j>=n||v[j]==null)break;s+=v[j];if(v[j]>0)nz++;
    if(L>=2&&nz>=2&&s===v[i]){h[i]=true;break}}}}
 return h}
function shuffle(v){const idx=[];v.forEach((x,i)=>{if(x!=null)idx.push(i)});const vals=idx.map(i=>v[i]);
 for(let i=vals.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[vals[i],vals[j]]=[vals[j],vals[i]]}
 const o=v.slice();idx.forEach((p,k)=>o[p]=vals[k]);return o}
function draw(v){const h=hits(v),S=$('svg');let x=30,pg=null,out='';const mx=Math.max(...K.v.filter(z=>z!=null),1);
 const xs=[];v.forEach((val,i)=>{if(pg!==null&&K.g[i]!==pg)x+=18;pg=K.g[i];xs.push(x);x+=15});
 out+=`<line x1="10" y1="40" x2="${x+10}" y2="40" stroke="#2A211C" stroke-width="6" stroke-linecap="round"/>`;
 v.forEach((val,i)=>{const len=val==null?26:40+250*Math.log(1+val)/Math.log(1+mx),col=K.c[i]||'#9a8f80';
  if(h[i])out+=`<line x1="${xs[i]}" y1="40" x2="${xs[i]}" y2="${40+len}" stroke="#D2281A" stroke-width="11" stroke-linecap="round"/>`;
  out+=`<line x1="${xs[i]}" y1="40" x2="${xs[i]}" y2="${40+len}" stroke="#2A211C" stroke-width="7" stroke-linecap="round"/>`;
  out+=`<line x1="${xs[i]}" y1="40" x2="${xs[i]}" y2="${40+len}" stroke="${col}" stroke-width="5" stroke-linecap="round" ${val==null?'stroke-dasharray="3 5"':''}><title>cuerda ${i+1} · color ${K.cc[i]||'?'} · valor ${val==null?'sin dato':val}</title></line>`;
  if(val!=null)out+=`<text x="${xs[i]+4}" y="${52+len}" font-size="11" fill="${h[i]?'#D2281A':'#2A211C'}" font-weight="${h[i]?700:400}" transform="rotate(60 ${xs[i]+4} ${52+len})">${val}</text>`});
 S.setAttribute('width',x+40);S.innerHTML=out;return h.filter(Boolean).length}
function hdraw(){const c=$('hist'),g=c.getContext('2d');g.clearRect(0,0,420,120);if(!hist.length)return;
 const m=Math.max(K.n,...hist)+1,cnt=new Array(m+1).fill(0);hist.forEach(z=>cnt[z]++);const top=Math.max(...cnt),w=400/(m+1);
 g.fillStyle='#8f8372';cnt.forEach((q,i)=>g.fillRect(10+i*w,110-100*q/top,Math.max(w-1,1),100*q/top));
 g.fillStyle='#D2281A';g.fillRect(10+K.n*w+w/2-1.5,5,3,110)}
function stats(){const b=hist.length;$('nb').textContent=b;if(!b){$('nmean').textContent='–';$('pv').textContent='–';hdraw();return}
 $('nmean').textContent=(hist.reduce((a,z)=>a+z,0)/b).toFixed(1).replace('.',',');
 $('pv').textContent=hist.filter(z=>z>=K.n).length+' de '+b;hdraw()}
function showReal(){stop();K.n=draw(K.v);$('nreal').textContent=K.n;$('nnow').textContent='–'}
function once(){const s=shuffle(K.v),n=draw(s);hist.push(n);$('nnow').textContent=n;stats()}
function stop(){if(timer){clearInterval(timer);timer=null}}
function load(i){stop();K=D[i];hist=[];$('sub').textContent=`${K.qu} (${K.kh}) · ${K.proc} · ${K.v.length} cuerdas colgantes`;showReal();stats()}
D.forEach((k,i)=>{const o=document.createElement('option');o.value=i;o.textContent=`${k.qu} · ${k.proc}`;$('sel').appendChild(o)});
$('sel').onchange=e=>load(+e.target.value);$('real').onclick=showReal;$('one').onclick=()=>{stop();once()};
$('many').onclick=()=>{stop();hist=[];let k=0;timer=setInterval(()=>{for(let q=0;q<(k<40?1:27);q++){if(k++>=999){stop();break}once()}},45)};
load(0);
</script></html>"""
out = pathlib.Path(a.out); out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(HTML.replace("__DATA__", json.dumps(data)), encoding="utf-8")
print(f"escrito {out} con {len(data)} quipus: " + ", ".join(f"{d['qu']} ({len(d['v'])} cuerdas)" for d in data))
