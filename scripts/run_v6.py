"""Pruebas v6: P1, C1, C2a, C2b, T1, R1. Solo agregados y descriptores por ficha (sin valores crudos).
uso: python -I scripts/run_v6.py DB SPLIT.json {discovery|confirmation} OUT.json [--B 999]
"""
import argparse, json, pathlib, sys, time
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))
import numpy as np  # noqa: E402
from quipu.data import load_fichas  # noqa: E402
from quipu.nulls import permute  # noqa: E402
from quipu.v6 import ordered_groups, p1_groups, c1_counts, c2_counts, t1_pairs, t1_stat, r1_counts  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("db"); ap.add_argument("split"); ap.add_argument("part"); ap.add_argument("out")
ap.add_argument("--B", type=int, default=999); ap.add_argument("--seed", type=int, default=20261128)
a = ap.parse_args()
fams = set(json.load(open(a.split))[a.part])
fichas = [f for f in load_fichas(a.db) if f.particion in fams and f.n_known >= 5]
rng = np.random.default_rng(a.seed)
B = a.B; t0 = time.time()
pv = lambda null, obs: float(((null >= obs).sum() + 1) / (len(null) + 1))

p1 = []                                   # (m, pos)
c1 = np.zeros(B + 1, np.int64); c1n = 0
c2a_b = np.zeros(B + 1); c2a_t = np.zeros(B + 1); c2b_b = np.zeros(B + 1); c2b_t = np.zeros(B + 1)
t1S = np.zeros(B + 1); t1N = np.zeros(B + 1)
r_k = []; r_n = []; digits = np.zeros(10, np.int64)
per = []
for f in fichas:
    gs = ordered_groups(f.grupo)
    d = {"qu": f.qu, "kh": f.kh, "n": f.n}
    pg = p1_groups(f.valor, gs); p1 += pg
    d["p1_grupos"] = len(pg); d["p1_borde"] = sum(1 for m, j in pg if j in (0, m - 1))
    d["p1_primera"] = sum(1 for m, j in pg if j == 0); d["p1_ultima"] = sum(1 for m, j in pg if j == m - 1)
    d["p1_ms"] = [m for m, _ in pg]
    r = c1_counts(f.color, gs, B, rng)
    if r is not None:
        c1 += r[0]; c1n += r[1]; d["c1_pares"] = r[1]; d["c1_identicos"] = int(r[0][0])
    r = c2_counts(f.valor, f.color, f.grupo, B, rng, "shift")
    if r is not None:
        c2a_b += r[0]; c2a_t += r[1]
    r = c2_counts(f.valor, f.color, f.grupo, B, rng, "within")
    if r is not None:
        c2b_b += r[0]; c2b_t += r[1]
    pairs = t1_pairs(f.valor, gs)
    if pairs:
        V = np.vstack([f.valor[None, :], permute(f.valor, B, rng, f.grupo)])
        S, N = t1_stat(V, pairs)
        t1S += S; t1N += N
        d["t1_pares"] = int(N[0]); d["t1_r"] = float(S[0] / N[0]) if N[0] else None
    k, n, dg = r1_counts(f.valor)
    r_k.append(k); r_n.append(n); digits += dg
    d["r1_n"] = n; d["r1_frac"] = k / n if n else None
    per.append(d)

# P1 nulo exacto
ms = np.array([m for m, _ in p1]); pos = np.array([j for _, j in p1])
first = int((pos == 0).sum()); last = int((pos == ms - 1).sum())
sim = np.random.default_rng(1).random((9999, len(ms)))
nf = (sim < 1 / ms).sum(1); ne = (sim < 2 / ms).sum(1)
P1 = {"grupos_con_suma": len(ms), "primera_obs": first, "ultima_obs": last, "borde_obs": first + last,
      "primera_esperada": float((1 / ms).sum()), "borde_esperado": float((2 / ms).sum()),
      "p_borde": pv(ne, first + last), "p_primera": pv(nf, first), "p_ultima": pv(nf, last)}
C1 = {"pares": c1n, "identicos_obs": int(c1[0]), "frac_obs": float(c1[0] / max(c1n, 1)),
      "identicos_null_mean": float(c1[1:].mean()), "frac_null": float(c1[1:].mean() / max(c1n, 1)), "p": pv(c1[1:], c1[0])}
ea = c2a_b / np.maximum(c2a_t, 1e-12); eb = c2b_b / np.maximum(c2b_t, 1e-12)
C2 = {"eta2_obs": float(ea[0]), "eta2_null_shift": float(ea[1:].mean()), "p_shift": pv(ea[1:], ea[0]),
      "eta2_obs_en_grupos": float(eb[0]), "eta2_null_within": float(eb[1:].mean()),
      "null_within_ci95": [float(np.percentile(eb[1:], 2.5)), float(np.percentile(eb[1:], 97.5))], "p_within": pv(eb[1:], eb[0])}
tr = t1S / np.maximum(t1N, 1)
T1 = {"pares": int(t1N[0]), "r_medio_obs": float(tr[0]), "r_medio_null": float(tr[1:].mean()),
      "null_ci95": [float(np.percentile(tr[1:], 2.5)), float(np.percentile(tr[1:], 97.5))], "p": pv(tr[1:], tr[0])}
rk = np.array(r_k); rn = np.array(r_n); br = np.random.default_rng(5); bs = []
for _ in range(2000):
    i = br.integers(0, len(rk), len(rk)); bs.append(rk[i].sum() / max(rn[i].sum(), 1))
R1 = {"valores_ge20": int(rn.sum()), "frac_multiplo10": float(rk.sum() / rn.sum()),
      "ci95": [float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))], "ultimo_digito": digits.tolist()}
out = {"config": vars(a), "fichas": len(fichas), "seconds": round(time.time() - t0, 1),
       "P1": P1, "C1": C1, "C2": C2, "T1": T1, "R1": R1, "per_ficha": per}
pathlib.Path(a.out).parent.mkdir(parents=True, exist_ok=True)
json.dump(out, open(a.out, "w"), indent=1)
print(json.dumps({k: out[k] for k in ("fichas", "seconds", "P1", "C1", "C2", "T1", "R1")}, indent=1))
