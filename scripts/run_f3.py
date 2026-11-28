"""F3 (PROTOCOL v5): khipus del mismo sitio vs. sitios distintos. Se ejecuta UNA vez. Solo agregados.
uso: python -I scripts/run_f3.py DB OUT.json [--B 999]
"""
import argparse, json, pathlib, sqlite3, sys, time
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))
import numpy as np  # noqa: E402
from quipu.data import load_fichas  # noqa: E402
from quipu.nulls import permute  # noqa: E402
from quipu.f3 import x_values, group_totals, match_counts, groups_of  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("db"); ap.add_argument("out")
ap.add_argument("--B", type=int, default=999); ap.add_argument("--seed", type=int, default=20261128)
ap.add_argument("--ncross", type=int, default=20)
ap.add_argument("--minsite", type=int, default=5)  # v5 = 5; otros valores = exploratorio post hoc
a = ap.parse_args()

con = sqlite3.connect(f"file:{a.db}?mode=ro", uri=True)
proc = dict(con.execute("select codigo_qu, procedencia from quipus"))
fichas = [f for f in load_fichas(a.db) if f.n_known >= 5 and proc.get(f.qu)]
site = np.array([proc[f.qu] for f in fichas])
sites, cnt = np.unique(site, return_counts=True)
big_sites = set(sites[cnt >= a.minsite].tolist())
elig = [i for i in range(len(fichas)) if site[i] in big_sites]
rng = np.random.default_rng(a.seed)
xv = {i: x_values(fichas[i].valor) for i in range(len(fichas))}
t0 = time.time()

Bn = a.B + 1
same_sum = np.zeros(Bn); same_n = 0
cross_sum = np.zeros(Bn); cross_n = 0
per_site = {s: [np.zeros(Bn), 0] for s in big_sites}
for y in elig:
    fy = fichas[y]
    gs = groups_of(fy.grupo)
    if not gs:
        continue
    Y = np.vstack([fy.valor[None, :], permute(fy.valor, a.B, rng)])
    T = group_totals(Y, gs)
    same = [x for x in elig if x != y and site[x] == site[y] and fichas[x].qu != fy.qu]
    others = [x for x in range(len(fichas)) if site[x] != site[y]]
    cross = rng.choice(others, min(a.ncross, len(others)), replace=False).tolist()
    for lst, kind in ((same, "same"), (cross, "cross")):
        if not lst:
            continue
        xs = np.concatenate([xv[x] for x in lst]) if lst else np.zeros(0)
        pid = np.concatenate([np.full(len(xv[x]), k) for k, x in enumerate(lst)]).astype(int)
        M = match_counts(T, xs, pid, len(lst)).sum(1)  # (Bn,) suma sobre pares
        if kind == "same":
            same_sum += M; same_n += len(lst)
            per_site[site[y]][0] += M; per_site[site[y]][1] += len(lst)
        else:
            cross_sum += M; cross_n += len(lst)


def summ(S, n):
    m = S / max(n, 1)
    return {"pares": int(n), "M_medio_obs": float(m[0]), "M_medio_null": float(m[1:].mean()),
            "razon": float(m[0] / max(m[1:].mean(), 1e-12)),
            "null_ci95": [float(np.percentile(m[1:], 2.5)), float(np.percentile(m[1:], 97.5))],
            "p": float(((m[1:] >= m[0]).sum() + 1) / (a.B + 1))}


out = {"config": vars(a), "seconds": round(time.time() - t0, 1),
       "fichas_con_procedencia": len(fichas), "sitios_ge5": sorted(big_sites), "fichas_en_sitios": len(elig),
       "same_site": summ(same_sum, same_n), "cross_site_control": summ(cross_sum, cross_n),
       "por_sitio": {s: summ(v[0], v[1]) for s, v in sorted(per_site.items()) if v[1]}}
pathlib.Path(a.out).parent.mkdir(parents=True, exist_ok=True)
json.dump(out, open(a.out, "w"), indent=1)
print(json.dumps({k: out[k] for k in ("seconds", "fichas_en_sitios", "same_site", "cross_site_control")}, indent=1))
