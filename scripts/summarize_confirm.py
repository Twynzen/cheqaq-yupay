"""Resumen de confirmación + hipótesis de sitio (v5 robustez, v7). Solo agregados.
uso: python -I scripts/summarize_confirm.py DB PREFIX(conf|disc)
"""
import json, pathlib, sqlite3, sys
import numpy as np
from math import comb, log
db, pre = sys.argv[1], sys.argv[2]
R = pathlib.Path("reports/private")
proc = dict(sqlite3.connect(f"file:{db}?mode=ro", uri=True).execute("select codigo_qu, procedencia from quipus"))


def fisher_greater(a, b, c, d):
    n1, n2, k = a + b, c + d, a + c
    den = comb(n1 + n2, k)
    return sum(comb(n1, x) * comb(n2, k - x) for x in range(a, min(n1, k) + 1)) / den


def chi2_sf_even(x, df):  # df par
    m = df // 2; t = x / 2; term = 1.0; s = 1.0
    for i in range(1, m):
        term *= t / i; s += term
    return float(np.exp(-t) * s)


for name in ["F1_N1_S0", "F2a_N1_S0", "F2b_N1_S0", "KFG_N1", "F1_N1_S1", "F2a_N1_S1", "F2b_N1_S1", "F1_N2_S0"]:
    f = R / f"{pre}_{name}.json"
    if not f.exists():
        continue
    d = json.load(open(f)); s = d["summary"]; pf = d["per_ficha"]
    obs = np.array([r["obs"] for r in pf]); nm = np.array([r["null_mean"] for r in pf]); sd = np.array([r["null_sd"] for r in pf])
    z = (obs.sum() - nm.sum()) / max(np.sqrt((sd ** 2).sum()), 1e-9)
    print(f"\n== {name}: fichas={s['fichas_evaluables']} con_suma real={s['frac_fichas_con_suma_obs']:.3f} nulo={s['frac_fichas_con_suma_nula_esperada']:.3f} "
          f"total={s['total_obs']}/{s['total_null_mean']:.1f} razon={s['ratio_obs_null']:.3f} exceso={s['excess']:.1f} IC={[round(x,1) for x in s['excess_ci95']]} z={z:.2f} BH={s['n_bh_sig_q05']} p<.05={s['n_p_lt_05']}")
    site = np.array([proc.get(r["qu"]) or "<sin>" for r in pf]); p = np.array([r["p"] for r in pf])
    bh = [(r["qu"], r["kh"], site[i], r["obs"], round(r["null_mean"], 2), r["p"]) for i, r in enumerate(pf) if r["bh_sig"]]
    print("  BH sig:", bh)
    inc = site == "Incahuasi"
    a, b = int((p[inc] < .05).sum()), int((p[inc] >= .05).sum()); c, dd = int((p[~inc] < .05).sum()), int((p[~inc] >= .05).sum())
    if inc.sum():
        X = -2 * np.log(p[inc]).sum()
        print(f"  Incahuasi: {a}/{a+b} con p<.05 vs resto {c}/{c+dd}; Fisher p={fisher_greater(a,b,c,dd):.2e}; Fisher combinado Incahuasi p={chi2_sf_even(X, 2*int(inc.sum())):.2e}; "
              f"exceso Incahuasi={obs[inc].sum()-nm[inc].sum():.1f} (obs {obs[inc].sum()} / nulo {nm[inc].sum():.1f}); resto={obs[~inc].sum()-nm[~inc].sum():.1f} (obs {obs[~inc].sum()} / nulo {nm[~inc].sum():.1f})")
    ex = obs - nm; tot = ex.sum(); loso = {}
    for sname in set(site.tolist()):
        if (site == sname).sum() >= 3:
            loso[sname] = tot - ex[site == sname].sum()
    k = sorted(loso.items(), key=lambda t: t[1])
    print(f"  LOSO exceso: min={k[0][1]:.1f} (sin {k[0][0]}), max={k[-1][1]:.1f} (sin {k[-1][0]})")

f = R / f"{pre}_color.json"
if f.exists():
    d = json.load(open(f)); print("\n== A1", d["A1"]); print("== A2", d["A2"])
f = R / f"{pre}_v6.json"
if f.exists():
    d = json.load(open(f))
    for k in ("P1", "C1", "C2", "T1", "R1"):
        print(f"\n== {k}", d[k])
    for lab, sel in (("Incahuasi", lambda q: proc.get(q) == "Incahuasi"), ("resto", lambda q: proc.get(q) != "Incahuasi")):
        rows = [r for r in d["per_ficha"] if sel(r["qu"]) and r["p1_grupos"]]
        ms = np.array([m for r in rows for m in r["p1_ms"]]); first = sum(r["p1_primera"] for r in rows)
        if len(ms):
            sim = (np.random.default_rng(1).random((9999, len(ms))) < 1 / ms).sum(1)
            print(f"  P1 {lab}: fichas={len(rows)} grupos={len(ms)} primera={first} esperada={float((1/ms).sum()):.1f} ultima={sum(r['p1_ultima'] for r in rows)} p={((sim>=first).sum()+1)/10000:.4f}")
