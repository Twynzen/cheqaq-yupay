"""Motivos del modelo de Huánuco (PROTOCOL v10). Solo agregados y códigos de quipu.
uso: python -I scripts/motivos.py DB MODELO.csv OUT.json [--B 999] [--seed 20261129]
"""
import argparse, csv, json, pathlib, sqlite3, sys, time
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))
import numpy as np  # noqa: E402
from quipu.data import load_fichas  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("db"); ap.add_argument("modelo"); ap.add_argument("out")
ap.add_argument("--B", type=int, default=999); ap.add_argument("--seed", type=int, default=20261129)
a = ap.parse_args()
rng = np.random.default_rng(a.seed)
MODEL_GROUPS = [(1, 2), (3, 6), (7, 12), (13, 21), (22, 24), (25, 25), (26, 26)]
NAMES = ["AABB", "ABAB", "CAB"]


def windows(grupo):
    """Inicios de ventanas de 4 cuerdas seguidas del mismo grupo resuelto."""
    g = np.asarray(grupo)
    if len(g) < 4:
        return np.zeros(0, int)
    ok = (g[:-3] != "") & (g[:-3] == g[1:-2]) & (g[:-3] == g[2:-1]) & (g[:-3] == g[3:])
    return np.where(ok)[0]


def motifs(V, w):
    """V: (b, n) con NaN. Devuelve (b, 3) con el número de ventanas AABB, ABAB y CAB."""
    if len(w) == 0:
        return np.zeros((len(V), 3))
    v1, v2, v3, v4 = V[:, w], V[:, w + 1], V[:, w + 2], V[:, w + 3]
    ok = (v1 > 0) & (v2 > 0) & (v3 > 0) & (v4 > 0)  # NaN da False
    aabb = ok & (v1 == v2) & (v3 == v4) & (v1 != v3)
    abab = ok & (v1 == v3) & (v2 == v4) & (v1 != v2)
    cab = ok & (v1 > v2) & (v2 == v3) & (v3 == v4)
    return np.stack([aabb.sum(1), abab.sum(1), cab.sum(1)], 1).astype(float)


def evaluate(valor, grupo):
    w = windows(grupo)
    perm = np.argsort(rng.random((a.B, len(valor))), axis=1)
    S = motifs(np.vstack([valor[None, :], valor[perm]]), w)
    mu, sd = S[1:].mean(0), S[1:].std(0)
    Z = np.where(sd > 0, (S - mu) / np.where(sd > 0, sd, 1), 0.0)
    T = Z.sum(1)
    p = lambda x: float(((x[1:] >= x[0]).sum() + 1) / (a.B + 1))  # noqa: E731
    return {"obs": S[0].tolist(), "azar": mu.tolist(), "M": float(T[0]), "p": p(T),
            "p_mot": [p(S[:, j]) for j in range(3)], "n": int(len(valor)), "ventanas": int(len(w))}, S


t0 = time.time()
rows = [r for r in csv.DictReader(open(a.modelo, encoding="utf-8-sig")) if "." not in r["cuerda"]]
mv = np.array([float(r["valor"]) for r in rows])
mg = [next(str(i) for i, (lo, hi) in enumerate(MODEL_GROUPS) if lo <= int(r["cuerda"]) <= hi) for r in rows]
modelo, _ = evaluate(mv, mg)

c = sqlite3.connect(f"file:{a.db}?mode=ro", uri=True)
proc = dict(c.execute("select codigo_qu, procedencia from quipus"))
res, AGG = [], np.zeros((a.B + 1, 3))
for f in load_fichas(a.db):
    if f.n_known < 10 or len(set(f.grupo.tolist()) - {""}) < 2:
        continue
    r, S = evaluate(f.valor, f.grupo.tolist())
    r.update(qu=f.qu, kh=f.kh, proc=proc.get(f.qu) or "sin procedencia")
    res.append(r); AGG += S

ps = np.array([r["p"] for r in res]); order = np.argsort(ps); m = len(ps)
q = np.empty(m); prev = 1.0
for rank in range(m, 0, -1):
    i = order[rank - 1]; prev = min(prev, ps[i] * m / rank); q[i] = prev
for r, qi in zip(res, q):
    r["q"] = float(qi); r["tipos"] = int(sum(x > 0 for x in r["obs"]))
sig = sorted([r for r in res if r["q"] < 0.05], key=lambda r: (-r["tipos"], -r["M"]))
by = {}
for r in sig:
    by[r["proc"]] = by.get(r["proc"], 0) + 1
V9 = ["QU0492", "QU0333", "QU0461", "QU0308", "QU0453", "QU0076", "QU0442", "QU0434"]
out = {"B": a.B, "seed": a.seed, "fichas_evaluables": m, "modelo": modelo,
       "agregado": {NAMES[j]: {"real": float(AGG[0, j]), "azar": float(AGG[1:, j].mean()),
                               "p": float(((AGG[1:, j] >= AGG[0, j]).sum() + 1) / (a.B + 1))} for j in range(3)},
       "fichas_con_algun_motivo": int(sum(r["tipos"] > 0 for r in res)),
       "fichas_con_los_tres": int(sum(r["tipos"] == 3 for r in res)),
       "sig_bh": len(sig), "sig_con_los_tres": int(sum(r["tipos"] == 3 for r in sig)),
       "sig_por_procedencia": dict(sorted(by.items(), key=lambda kv: -kv[1])),
       "candidatos_v9": [r for r in res if r["qu"] in V9], "top": sig[:15], "segundos": round(time.time() - t0, 1)}
pathlib.Path(a.out).parent.mkdir(parents=True, exist_ok=True)
json.dump(out, open(a.out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps({k: out[k] for k in out if k not in ("top", "candidatos_v9")}, ensure_ascii=False))
fmt = lambda r: f"{r['qu']} {r['proc'][:26]:26s} n {r['n']:4d} obs {r['obs']} azar {[round(x, 2) for x in r['azar']]} M {r['M']:.1f} q {r['q']:.4f}"  # noqa: E731
print("--- top"); [print(fmt(r)) for r in out["top"]]
print("--- candidatos v9"); [print(fmt(r)) for r in out["candidatos_v9"]]
