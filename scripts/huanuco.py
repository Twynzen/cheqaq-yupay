"""Firma del modelo de Huánuco (PROTOCOL v9). Solo agregados y códigos de quipu.
uso: python -I scripts/huanuco.py DB MODELO.csv OUT.json [--B 999] [--seed 20261128]
"""
import argparse, csv, json, pathlib, sqlite3, sys, time
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))
import numpy as np  # noqa: E402
from quipu.data import load_fichas  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("db"); ap.add_argument("modelo"); ap.add_argument("out")
ap.add_argument("--B", type=int, default=999); ap.add_argument("--seed", type=int, default=20261128)
a = ap.parse_args()
rng = np.random.default_rng(a.seed)
MODEL_GROUPS = [(1, 2), (3, 6), (7, 12), (13, 21), (22, 24), (25, 25), (26, 26)]  # bases del reto


def layout(grupo):
    """Índices fijos por posición: pares vecinos del mismo grupo, pares vecinos de grupos distintos, grupos."""
    g = np.asarray(grupo)
    ok = (g[:-1] != "") & (g[1:] != "")
    same = np.where(ok & (g[:-1] == g[1:]))[0]
    diff = np.where(ok & (g[:-1] != g[1:]))[0]
    groups = [np.where(g == x)[0] for x in dict.fromkeys(g.tolist()) if x != ""]
    return same, diff, [ix for ix in groups if len(ix) >= 2]


def components(V, C, lay):
    """V: (b, n) valores con NaN; C: (b, n) códigos de color enteros (0 = sin color). Devuelve (b, 3)."""
    same, diff, groups = lay
    a_, b_ = V[:, same], V[:, same + 1]
    rep = ((a_ == b_) & (a_ > 0)).sum(1)
    sub = np.zeros(len(V), np.int64)
    for ix in groups:
        t = V[:, ix].sum(1)  # NaN si falta algún valor
        sub += (np.isfinite(t) & (t > 0) & (np.mod(t, 100) == 0))
    cs, cd = C[:, same], C[:, same + 1]
    col = ((cs == cd) & (cs > 0)).sum(1)
    ds, dd = C[:, diff], C[:, diff + 1]
    col = col + ((ds != dd) & (ds > 0) & (dd > 0)).sum(1)
    return np.stack([rep, sub, col], 1).astype(float)


def evaluate(valor, color, grupo):
    lay = layout(grupo)
    codes = {c: i + 1 for i, c in enumerate(sorted(set(color) - {""}))}
    c = np.array([codes.get(x, 0) for x in color])
    n = len(valor)
    perm = np.argsort(rng.random((a.B, n)), axis=1)
    V = np.vstack([valor[None, :], valor[perm]]); C = np.vstack([c[None, :], c[perm]])
    S = components(V, C, lay)
    mu, sd = S[1:].mean(0), S[1:].std(0)
    Z = np.where(sd > 0, (S - mu) / np.where(sd > 0, sd, 1), 0.0)
    T = Z.sum(1)
    p = lambda x: float(((x[1:] >= x[0]).sum() + 1) / (a.B + 1))  # noqa: E731
    k = valor[np.isfinite(valor) & (valor > 0)]
    return {"obs": S[0].tolist(), "null_mean": mu.tolist(), "z": Z[0].tolist(), "Z": float(T[0]),
            "p_comp": [p(S[:, j]) for j in range(3)], "p": p(T),
            "dec": float((np.mod(k, 10) == 0).mean()) if len(k) else None,
            "n": int(n), "grupos": len(set(grupo) - {""})}, S


t0 = time.time()
# control: el modelo
rows = [r for r in csv.DictReader(open(a.modelo, encoding="utf-8-sig")) if "." not in r["cuerda"]]
mv = np.array([float(r["valor"]) for r in rows]); mc = [r["color_ascher"] for r in rows]
mg = [next(str(i) for i, (lo, hi) in enumerate(MODEL_GROUPS) if lo <= int(r["cuerda"]) <= hi) for r in rows]
modelo, _ = evaluate(mv, mc, mg)

c = sqlite3.connect(f"file:{a.db}?mode=ro", uri=True)
proc = dict(c.execute("select codigo_qu, procedencia from quipus"))
todas = load_fichas(a.db)
res, AGG = [], np.zeros((a.B + 1, 3))
agg_site = {}
for f in todas:
    if f.n_known < 10 or len(set(f.grupo.tolist()) - {""}) < 2:
        continue
    r, S = evaluate(f.valor, f.color.tolist(), f.grupo.tolist())
    r.update(qu=f.qu, kh=f.kh, proc=proc.get(f.qu) or "sin procedencia")
    res.append(r); AGG += S
    agg_site.setdefault(r["proc"], np.zeros((a.B + 1, 3)))
    agg_site[r["proc"]] += S

# BH
ps = np.array([r["p"] for r in res]); order = np.argsort(ps); m = len(ps)
q = np.empty(m); prev = 1.0
for rank in range(m, 0, -1):
    i = order[rank - 1]; prev = min(prev, ps[i] * m / rank); q[i] = prev
for r, qi in zip(res, q):
    r["q"] = float(qi); r["n_comp_sig"] = int(sum(x < 0.05 for x in r["p_comp"]))
sig = [r for r in res if r["q"] < 0.05]
sig.sort(key=lambda r: (-r["n_comp_sig"], -(r["dec"] or 0), -r["Z"]))
seen, top = set(), []
for r in sig:
    if r["qu"] not in seen:
        seen.add(r["qu"]); top.append(r)

names = ["REP", "SUB", "COL"]
agg = lambda M: {names[j]: {"real": float(M[0, j]), "azar": float(M[1:, j].mean()),  # noqa: E731
                             "p": float(((M[1:, j] >= M[0, j]).sum() + 1) / (a.B + 1))} for j in range(3)}
by_site = {}
for r in res:
    d = by_site.setdefault(r["proc"], {"fichas": 0, "sig": 0}); d["fichas"] += 1; d["sig"] += r["q"] < 0.05
out = {"B": a.B, "seed": a.seed, "fichas_total": len(todas), "fichas_evaluables": m,
       "no_evaluables": len(todas) - m, "modelo": modelo, "agregado": agg(AGG),
       "sig_bh": len(sig), "quipus_sig": len(seen), "esperadas_p05": 0.05 * m,
       "p_lt_05": int((ps < 0.05).sum()),
       "dec_mediana_corpus": float(np.median([r["dec"] for r in res if r["dec"] is not None])),
       "por_procedencia": {k: {**v, "agregado": agg(agg_site[k])} for k, v in
                           sorted(by_site.items(), key=lambda kv: -kv[1]["sig"]) if v["sig"] > 0 or v["fichas"] >= 15},
       "top": top[:12], "segundos": round(time.time() - t0, 1)}
pathlib.Path(a.out).parent.mkdir(parents=True, exist_ok=True)
json.dump(out, open(a.out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps({k: out[k] for k in out if k not in ("top", "por_procedencia")}, ensure_ascii=False, indent=1))
print("--- por procedencia")
for k, v in out["por_procedencia"].items():
    print(f"{k[:40]:40s} fichas {v['fichas']:3d} sig {v['sig']:3d} | " +
          " ".join(f"{n} {v['agregado'][n]['real']:.0f}/{v['agregado'][n]['azar']:.1f}" for n in names))
print("--- top")
for r in out["top"]:
    print(r["qu"], r["kh"], r["proc"][:28], "n", r["n"], "g", r["grupos"], "obs", r["obs"],
          "azar", [round(x, 1) for x in r["null_mean"]], "pc", r["p_comp"], "Z %.1f" % r["Z"],
          "q %.4f" % r["q"], "dec %.2f" % (r["dec"] or 0))
