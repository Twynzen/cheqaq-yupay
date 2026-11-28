"""Experimento F1: cuerdas suma observadas vs nulos (N1/N2). Salida: solo agregados por ficha (sin valores crudos).

uso: python -I scripts/run_f1.py DB SPLIT.json {discovery|confirmation} {N1|N2} OUT.json [--B 999] [--lmax 12] [--tol 0] [--zero]
"""
import argparse
import json
import pathlib
import sys
import time

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))
import numpy as np  # noqa: E402
from quipu.data import load_fichas  # noqa: E402
from quipu.nulls import permute  # noqa: E402
from quipu.relations import sum_cord_matrix, kfg_sequence, kfg_pp_matrix  # noqa: E402
from quipu.relations_f2 import groups_of, f2a_count, f2b_count  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("db"); ap.add_argument("split"); ap.add_argument("part"); ap.add_argument("null"); ap.add_argument("out")
ap.add_argument("--B", type=int, default=999); ap.add_argument("--lmax", type=int, default=12)
ap.add_argument("--tol", type=float, default=0.0); ap.add_argument("--zero", action="store_true")
ap.add_argument("--seed", type=int, default=7)
ap.add_argument("--family", default="F1", choices=["F1", "F2a", "F2b", "KFG"])
a = ap.parse_args()

fams = set(json.load(open(a.split))[a.part])
fichas = [f for f in load_fichas(a.db, zero_if_no_knots=a.zero) if f.particion in fams and f.n_known >= 5]
rng = np.random.default_rng(a.seed)
t0 = time.time()
res = []
for f in fichas:
    gs = groups_of(f.grupo)
    valor = f.valor
    if a.family == "KFG":
        valor = kfg_sequence(f.valor)
        if np.isfinite(valor).sum() < 5:
            continue
        stat = lambda V: kfg_pp_matrix(V).sum(axis=1)
    elif a.family == "F1":
        stat = lambda V: sum_cord_matrix(V, a.lmax, a.tol).sum(axis=1)
    elif a.family == "F2a":
        stat = lambda V: f2a_count(V, gs)
    else:
        stat = lambda V: f2b_count(V, gs)
    if a.family in ("F2a", "F2b") and len(gs) < (2 if a.family == "F2a" else 3):
        continue
    obs = int(stat(valor[None, :])[0])
    blocks = f.grupo if a.null == "N2" and a.family != "KFG" else None
    S = np.zeros(a.B, dtype=np.int32)
    chunk = 200 if len(valor) < 300 else 20
    for s in range(0, a.B, chunk):
        b = min(chunk, a.B - s)
        V = permute(valor, b, rng, blocks)
        S[s:s + b] = stat(V)
    k = int((S >= obs).sum())
    res.append({"qu": f.qu, "kh": f.kh, "n": len(valor), "n_known": int(np.isfinite(valor).sum()), "obs": obs,
                "null_mean": float(S.mean()), "null_sd": float(S.std()),
                "null_any": float((S > 0).mean()), "p": (k + 1) / (a.B + 1)})
el = time.time() - t0

# agregados
p = np.array([r["p"] for r in res]); m = len(p)
order = np.argsort(p); thr = 0
for rank, i in enumerate(order, 1):
    if p[i] <= 0.05 * rank / m:
        thr = rank
bh = set(order[:thr].tolist())
for i, r in enumerate(res):
    r["bh_sig"] = i in bh
obs = np.array([r["obs"] for r in res]); nm = np.array([r["null_mean"] for r in res])
boot = []
brng = np.random.default_rng(123)
for _ in range(2000):
    idx = brng.integers(0, m, m)
    boot.append((obs[idx] - nm[idx]).sum())
summary = {
    "config": vars(a), "fichas_evaluables": m, "seconds": round(el, 1),
    "frac_fichas_con_suma_obs": float((obs > 0).mean()),
    "frac_fichas_con_suma_nula_esperada": float(np.mean([r["null_any"] for r in res])),
    "total_obs": int(obs.sum()), "total_null_mean": float(nm.sum()),
    "excess": float(obs.sum() - nm.sum()), "excess_ci95": [float(np.percentile(boot, 2.5)), float(np.percentile(boot, 97.5))],
    "ratio_obs_null": float(obs.sum() / max(nm.sum(), 1e-9)),
    "n_bh_sig_q05": len(bh), "n_p_lt_05": int((p < 0.05).sum()),
}
pathlib.Path(a.out).parent.mkdir(parents=True, exist_ok=True)
json.dump({"summary": summary, "per_ficha": res}, open(a.out, "w"), indent=1)
print(json.dumps(summary, indent=1))
