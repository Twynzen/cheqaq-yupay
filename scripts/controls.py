"""Controles positivo (sumas plantadas) y negativo (réplicas nulas tratadas como reales). Solo agregados.

Para cada ficha evaluable del descubrimiento:
  base = una réplica N1 (sin estructura por construcción)
  NEG: p de la base frente a su propio nulo -> la tasa p<0.05 debe ser ~5 %
  POS(k): en la base se plantan k cuerdas suma (familia elegida) -> potencia = tasa p<0.05
uso: python -I scripts/controls.py DB SPLIT.json {F1|KFG} [--B 199] [--k 1 2 4]
"""
import argparse
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))
import numpy as np  # noqa: E402
from quipu.data import load_fichas  # noqa: E402
from quipu.nulls import permute  # noqa: E402
from quipu.relations import sum_cord_matrix, kfg_sequence, kfg_pp_matrix  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("db"); ap.add_argument("split"); ap.add_argument("family")
ap.add_argument("--B", type=int, default=199); ap.add_argument("--k", type=int, nargs="+", default=[1, 2, 4])
a = ap.parse_args()
rng = np.random.default_rng(11)
fams = set(json.load(open(a.split))["discovery"])
zero = a.family == "KFG"
F = [f for f in load_fichas(a.db, zero_if_no_knots=zero) if f.particion in fams]
if zero:
    seqs = [kfg_sequence(f.valor) for f in F]
    stat = lambda V: kfg_pp_matrix(V).sum(axis=1)
    Lr = (3, 5)
else:
    seqs = [f.valor for f in F]
    stat = lambda V: sum_cord_matrix(V, 12, 0).sum(axis=1)
    Lr = (2, 4)
seqs = [s for s in seqs if np.isfinite(s).sum() >= 10]


def pval(v):
    obs = stat(v[None, :])[0]
    S = stat(permute(v, a.B, rng))
    return ((S >= obs).sum() + 1) / (a.B + 1)


def plant(v, k):
    v = v.copy()
    n = len(v)
    done = 0
    for _ in range(50 * k):
        if done == k:
            break
        L = int(rng.integers(Lr[0], Lr[1] + 1))
        i = int(rng.integers(0, n))
        side = rng.choice([-1, 1])
        blk = np.arange(i - L, i) if side < 0 else np.arange(i + 1, i + 1 + L)
        if blk.min() < 0 or blk.max() >= n or not np.isfinite(v[blk]).all() or not np.isfinite(v[i]):
            continue
        s = v[blk].sum()
        if zero and s < 11:
            continue
        v[i] = s
        done += 1
    return v, done


neg, pos = [], {k: [] for k in a.k}
for v in seqs:
    base = permute(v, 1, rng)[0]
    neg.append(pval(base) < 0.05)
    for k in a.k:
        pv, d = plant(base, k)
        if d == k:
            pos[k].append(pval(pv) < 0.05)
out = {"family": a.family, "fichas": len(seqs), "B": a.B,
       "negativo_tasa_p<0.05": float(np.mean(neg)),
       "positivo_potencia_p<0.05": {k: (float(np.mean(x)) if x else None, len(x)) for k, x in pos.items()}}
print(json.dumps(out, indent=1))
pathlib.Path("reports/private").mkdir(parents=True, exist_ok=True)
json.dump(out, open(f"reports/private/controls_{a.family}.json", "w"), indent=1)
