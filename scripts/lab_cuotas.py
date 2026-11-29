"""Lab CUOTAS: ¿los valores de un quipu son cuotas (proporciones simples de una base)? Regla en lab/cuotas_prereg.md.
Solo agregados y códigos de quipu.
uso: python -I scripts/lab_cuotas.py DB MODELO.csv OUT.json [--B 999] [--seed 20261130] [--sint] [--sint-cuotas 30]
"""
import argparse, csv, json, math, pathlib, sqlite3, sys, time
from types import SimpleNamespace
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))
import numpy as np  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("db"); ap.add_argument("modelo"); ap.add_argument("out")
ap.add_argument("--B", type=int, default=999); ap.add_argument("--seed", type=int, default=20261130)
ap.add_argument("--sint", action="store_true", help="corpus sintético: no abre la base")
ap.add_argument("--sint-cuotas", type=int, default=30, help="fichas de cuota entre las 300 sintéticas")
a = ap.parse_args()
rng = np.random.default_rng(a.seed)
B = a.B
MODEL_GROUPS = [(1, 2), (3, 6), (7, 12), (13, 21), (22, 24), (25, 25), (26, 26)]
QGRID = list(range(2, 61)) + [64, 70, 75, 80, 90, 100, 120, 125, 150, 200, 250, 300, 400, 500, 1000]
RATIOS = [(2, 1), (3, 1), (3, 2), (4, 1), (4, 3), (5, 1), (5, 2), (5, 3), (5, 4)]
RNAMES = [f"{p}:{q}" for p, q in RATIOS]
DECB = [100.0, 500.0] + [1000.0 * k for k in range(1, 11)]
P0 = 0.12  # P(último dígito 0) para valores >= 10 bajo una ley 1/v
SIN = "sin procedencia"
EPS = 1e-9


def pval(x):
    return float(((x[1:] >= x[0] - 1e-12).sum() + 1) / (len(x)))


def bh(ps):
    ps = np.asarray(ps, float); m = len(ps); q = np.empty(m); prev = 1.0
    order = np.argsort(ps)
    for rank in range(m, 0, -1):
        i = order[rank - 1]; prev = min(prev, ps[i] * m / rank); q[i] = prev
    return q


def binom_sf(k, m, p):
    return float(sum(math.comb(m, i) * p ** i * (1 - p) ** (m - i) for i in range(k, m + 1)))


def limpio(valor):
    """NaN = desconocido o no entero; 0 = cero conocido; resto enteros positivos."""
    v = np.asarray(valor, float).copy()
    v[~np.isfinite(v) | (v < 0) | (v != np.round(v))] = np.nan
    return v


class Pool:
    """Una entrada por (ficha, valor distinto), ordenadas por valor. Los candidatos excluyen el quipu propio."""

    def __init__(self, fichas):
        v, q, pr = [], [], []
        self.qcode, self.pcode = {}, {}
        for f in fichas:
            d = np.unique(f.val[f.val > 0])
            v.append(d)
            q.append(np.full(len(d), self.qcode.setdefault(f.qu, len(self.qcode))))
            pr.append(np.full(len(d), self.pcode.setdefault(f.proc, len(self.pcode))))
        v = np.concatenate(v); o = np.argsort(v, kind="stable")
        self.v = v[o]; self.q = np.concatenate(q)[o]; self.p = np.concatenate(pr)[o]
        nq = {}
        for f in fichas:
            nq.setdefault(f.proc, set()).add(f.qu)
        self.site_ok = {k for k, s in nq.items() if len(s) >= 10 and k != SIN}

    @staticmethod
    def _win(arr, d):
        """Vecindad ±25 % (factor 1,25); si tiene menos de 5 entradas, factor 2; si aún no, o un solo valor: fijo."""
        for f in (1.25, 2.0):
            c = arr[np.searchsorted(arr, d / f - EPS):np.searchsorted(arr, d * f + EPS, "right")]
            if len(c) >= 5:
                return c if c[0] != c[-1] else None
        return None

    def cands(self, D, qu, proc=None):
        base = self.q != self.qcode.get(qu, -1)
        pv = self.v[base]
        ps = self.v[base & (self.p == self.pcode.get(proc, -1))] if proc is not None else None
        out = []
        for d in D:
            c = self._win(ps, d) if ps is not None else None
            out.append(c if c is not None else self._win(pv, d))
        return out


def jitter_cands(D):
    out = []
    for d in D:
        lo, hi = math.ceil(0.8 * d - EPS), math.floor(1.25 * d + EPS)
        out.append(np.arange(lo, hi + 1, dtype=float) if hi > lo else None)
    return out


def draw(D, cands):
    """(B, K): cada valor distinto se reemplaza por un candidato; se repite el sorteo de los que colisionan (6 rondas)."""
    M = np.empty((B, len(D)))
    for j, c in enumerate(cands):
        M[:, j] = D[j] if c is None else c[rng.integers(0, len(c), B)]
    for _ in range(6):
        order = np.argsort(M, 1, kind="stable"); Ms = np.take_along_axis(M, order, 1)
        eq = Ms[:, 1:] == Ms[:, :-1]
        ds = np.zeros(Ms.shape, bool); ds[:, 1:] |= eq; ds[:, :-1] |= eq
        dup = np.zeros(Ms.shape, bool); np.put_along_axis(dup, order, ds, 1)
        if not dup.any():
            break
        for j in np.where(dup.any(0))[0]:
            c = cands[j]
            if c is not None:
                rows = np.where(dup[:, j])[0]
                M[rows, j] = c[rng.integers(0, len(c), len(rows))]
    return M


def U_stat(Dm):
    """T1. max_q f(q)·ln q sobre la rejilla; f = fracción de valores distintos divisibles por q."""
    Di = Dm.astype(np.int64); best = np.zeros(len(Di)); arg = np.zeros(len(Di), int)
    for q in QGRID:
        s = (Di % q == 0).mean(1) * math.log(q)
        u = s > best; best[u] = s[u]; arg[u] = q
    return best, arg


def W_stat(V, Dm, gcomp):
    """T3. Mejor base: fracción de valores distintos v < N con 100·v/N entero en 1..50. (b, 3): todo, interna, decimal."""
    mx = Dm.max(1)

    def frac(N):
        ok = np.isfinite(N) & (N >= 100)
        Nn = np.where(ok, N, 1.0)[:, None]
        h = (Dm < Nn) & (np.mod(100 * Dm, Nn) == 0) & (100 * Dm <= 50 * Nn)
        return np.where(ok, h.mean(1), 0.0)

    wi = np.maximum(frac(mx), frac(np.nansum(V, 1)))
    for ix in gcomp:
        wi = np.maximum(wi, frac(V[:, ix].sum(1)))
    wd = np.zeros(len(V))
    for N in DECB:
        wd = np.maximum(wd, frac(np.where(N >= mx, N, np.nan)))
    return np.stack([np.maximum(wi, wd), wi, wd], 1)


def ratio_counts(V, same):
    """T2. (b, 10): pares vecinos del mismo grupo, desiguales, por razón; última columna = pares desiguales válidos."""
    x, y = V[:, same], V[:, same + 1]
    ok = (x > 0) & (y > 0) & (x != y)
    hi = np.where(ok, np.maximum(x, y), 0.0); lo = np.where(ok, np.minimum(x, y), 1.0)
    out = [(ok & (hi * q == lo * p)).sum(1) for p, q in RATIOS] + [ok.sum(1)]
    return np.stack(out, 1).astype(float)


def pair_pi(ca, cb):
    """P(razón simple) y P(2:1) de un par desigual sorteado en las vecindades de sus dos valores (exacto)."""
    ua, wa = np.unique(ca, return_counts=True); ub, wb = np.unique(cb, return_counts=True)
    hi = np.maximum(ua[:, None], ub[None, :]); lo = np.minimum(ua[:, None], ub[None, :])
    Wt = np.outer(wa, wb).astype(float) * (hi != lo)
    s = np.zeros(hi.shape, bool)
    for p, q in RATIOS:
        s |= (hi * q == lo * p)
    tot = Wt.sum()
    return (float((Wt * s).sum() / tot), float((Wt * (hi == 2 * lo)).sum() / tot)) if tot > 0 else (0.0, 0.0)


def motif_instances(val, grupo):
    """Instancias únicas (tipo, menor, mayor) de AABB, ABAB y CAB según la regla de scripts/motivos.py."""
    g = np.asarray(grupo); out = set()
    if len(g) < 4:
        return out
    ok = (g[:-3] != "") & (g[:-3] == g[1:-2]) & (g[:-3] == g[2:-1]) & (g[:-3] == g[3:])
    for w in np.where(ok)[0]:
        v1, v2, v3, v4 = val[w:w + 4]
        if not (v1 > 0 and v2 > 0 and v3 > 0 and v4 > 0):
            continue
        if v1 == v2 and v3 == v4 and v1 != v3:
            out.add(("AABB", min(v1, v3), max(v1, v3)))
        if v1 == v3 and v2 == v4 and v1 != v2:
            out.add(("ABAB", min(v1, v2), max(v1, v2)))
        if v1 > v2 and v2 == v3 and v3 == v4:
            out.add(("CAB", v2, v1))
    return out


def evaluate(f, pool):
    val = f.val; g = np.asarray(f.grupo); n = len(val)
    pos = np.where(val > 0)[0]
    D, inv = np.unique(val[pos], return_inverse=True); K = len(D)
    ngr = len(set(g.tolist()) - {""})
    r = {"qu": f.qu, "kh": f.kh, "proc": f.proc, "n": int(n), "n_known": int(np.isfinite(f.raw).sum()),
         "grupos": ngr, "K": int(K)}
    S = {}
    casa = r["n_known"] >= 10 and ngr >= 2
    r["casa"] = bool(casa)
    if K == 0:
        return r, S
    D10 = D[D >= 10]
    r["m10"] = int(len(D10)); r["k10"] = int((D10 % 10 == 0).sum()); r["k5"] = int((D10 % 5 == 0).sum())
    r["lead1"] = int(sum(str(int(x))[0] == "1" for x in D))
    r["dec_cuerdas"] = float((val[pos] % 10 == 0).mean())
    if not casa:
        return r, S
    cands = pool.cands(D, f.qu)
    r["fijos"] = int(sum(c is None for c in cands)); r["fijos_ge10"] = int(sum(c is None and d >= 10 for c, d in zip(cands, D)))
    Dall = np.vstack([D[None, :], draw(D, cands)])
    Vnv = np.full((B + 1, n), np.nan); Vnv[:, pos] = Dall[:, inv]; Vnv[:, val == 0] = 0.0
    # T1 y T3
    if K >= 8:
        u, arg = U_stat(Dall)
        uj, _ = U_stat(np.vstack([D[None, :], draw(D, jitter_cands(D))]))
        sd = u[1:].std()
        r["T1"] = {"U": float(u[0]), "q": int(arg[0]), "azar": float(u[1:].mean()),
                   "z": float((u[0] - u[1:].mean()) / sd) if sd > 0 else 0.0, "p": pval(u),
                   "azar_j": float(uj[1:].mean()), "p_j": pval(uj),
                   "f10": float((D % 10 == 0).mean()), "f5": float((D % 5 == 0).mean())}
        S["T1"] = u[:, None]; S["T1j"] = uj[:, None]
        if f.proc in pool.site_ok:
            us, _ = U_stat(np.vstack([D[None, :], draw(D, pool.cands(D, f.qu, proc=f.proc))]))
            r["T1"]["p_sitio"] = pval(us); S["T1s"] = us[:, None]
        gcomp = [ix for ix in (np.where(g == x)[0] for x in dict.fromkeys(g.tolist()) if x != "")
                 if len(ix) >= 2 and np.isfinite(val[ix]).all()]
        w = W_stat(Vnv, Dall, gcomp)
        r["T3"] = {"W": float(w[0, 0]), "azar": float(w[1:, 0].mean()), "p": pval(w[:, 0]),
                   "W_int": float(w[0, 1]), "azar_int": float(w[1:, 1].mean()), "p_int": pval(w[:, 1]),
                   "W_dec": float(w[0, 2]), "azar_dec": float(w[1:, 2].mean()), "p_dec": pval(w[:, 2]),
                   "bases_grupo": len(gcomp)}
        S["T3"] = w
    # T2
    same = np.where((g[:-1] != "") & (g[:-1] == g[1:]))[0]
    if len(same):
        perm = np.argsort(rng.random((B, n)), axis=1)
        c1 = ratio_counts(np.vstack([val[None, :], val[perm]]), same)
        c3 = ratio_counts(Vnv, same)
        if c1[0, 9] >= 5:
            rs1, rs3 = c1[:, :9].sum(1), c3[:, :9].sum(1)
            r["T2"] = {"pares": int(c1[0, 9]), "RS": float(rs1[0]), "R21": float(c1[0, 0]),
                       "azar_nv": float(rs3[1:].mean()), "p": pval(rs3),
                       "azar_n1": float(rs1[1:].mean()), "p_n1": pval(rs1),
                       "p21_nv": pval(c3[:, 0]), "p21_n1": pval(c1[:, 0])}
            S["T2n1"] = c1; S["T2nv"] = c3
    # motivos (nulo de vecindad, exacto por instancia)
    inst = motif_instances(val, g)
    if inst:
        cd = {float(d): (c if c is not None else np.array([d])) for d, c in zip(D, cands)}
        mm = []
        for t, lo_, hi_ in sorted(inst):
            pi_s, pi_21 = pair_pi(cd[float(lo_)], cd[float(hi_)])
            mm.append({"tipo": t, "simple": bool(any(hi_ * q == lo_ * p for p, q in RATIOS)),
                       "dos": bool(hi_ == 2 * lo_), "pi_s": pi_s, "pi_21": pi_21})
        S["mot"] = mm
        r["motivos"] = {"instancias": len(mm), "simples": sum(x["simple"] for x in mm), "dos": sum(x["dos"] for x in mm),
                        "azar_simples": sum(x["pi_s"] for x in mm), "azar_dos": sum(x["pi_21"] for x in mm)}
    # T4
    if r["m10"] >= 8:
        r["T4"] = {"m": r["m10"], "k": r["k10"], "frac": r["k10"] / r["m10"], "p": binom_sf(r["k10"], r["m10"], P0)}
    return r, S


def synth():
    """Corpus sintético: 300 fichas, las últimas --sint-cuotas son de cuota. Valida tamaño y potencia de la regla."""
    out = []
    for i in range(300):
        cuota = i >= 300 - a.sint_cuotas
        q = int(rng.choice([5, 10, 20, 40])) if cuota else 1
        vals, grp = [], []
        for gi in range(int(rng.integers(3, 9))):
            mu = rng.normal(1.2, 0.7) if cuota else rng.normal(2.5, 1.0)
            for _ in range(int(rng.integers(3, 9))):
                u = rng.random()
                if vals and grp[-1] == str(gi) and u < 0.3:
                    v = vals[-1]
                elif cuota and vals and u < 0.45:
                    v = vals[-1] * 2
                else:
                    v = q * max(1, int(round(math.exp(mu + 0.5 * rng.normal()))))
                vals.append(float(v)); grp.append(str(gi))
        v = np.array(vals); v[rng.random(len(v)) < 0.05] = np.nan
        out.append(SimpleNamespace(qu=f"S{i:04d}", kh="K", proc="sint-A" if i % 2 else "sint-B", raw=v,
                                   val=limpio(v), grupo=np.array(grp), tipo="cuota" if cuota else "conteo"))
    return out


t0 = time.time()
rows = [r for r in csv.DictReader(open(a.modelo, encoding="utf-8-sig")) if "." not in r["cuerda"]]
mv = np.array([float(r["valor"]) for r in rows])
mg = np.array([next(str(i) for i, (lo, hi) in enumerate(MODEL_GROUPS) if lo <= int(r["cuerda"]) <= hi) for r in rows])
modelo_f = SimpleNamespace(qu="MODELO", kh="QU10001", proc="Huánuco (modelo)", raw=mv, val=limpio(mv), grupo=mg)

if a.sint:
    fichas = synth()
else:
    from quipu.data import load_fichas  # noqa: E402
    c = sqlite3.connect(f"file:{a.db}?mode=ro", uri=True)
    proc = dict(c.execute("select codigo_qu, procedencia from quipus"))
    fichas = [SimpleNamespace(qu=f.qu, kh=f.kh, proc=proc.get(f.qu) or SIN, raw=f.valor, val=limpio(f.valor),
                              grupo=f.grupo) for f in load_fichas(a.db)]
pool = Pool(fichas)
no_enteros = int(sum((np.isfinite(f.raw) & ~np.isfinite(f.val)).sum() for f in fichas))


def mot_test(mm):
    ps_, p2_ = np.array([x["pi_s"] for x in mm]), np.array([x["pi_21"] for x in mm])
    ns = (rng.random((B, len(mm))) < ps_).sum(1); n2 = (rng.random((B, len(mm))) < p2_).sum(1)
    os_, o2 = sum(x["simple"] for x in mm), sum(x["dos"] for x in mm)
    return {"instancias": len(mm),
            "simples": {"real": int(os_), "azar": float(ps_.sum()), "p": float(((ns >= os_).sum() + 1) / (B + 1))},
            "dos_a_uno": {"real": int(o2), "azar": float(p2_.sum()), "p": float(((n2 >= o2).sum() + 1) / (B + 1))}}


modelo, mS = evaluate(modelo_f, pool)
mc1, mc3 = mS["T2n1"], mS["T2nv"]
modelo["T2"]["por_razon"] = {RNAMES[j]: {"real": float(mc1[0, j]), "azar_n1": float(mc1[1:, j].mean()),
                                         "azar_nv": float(mc3[1:, j].mean())} for j in range(9)}
modelo["motivos"]["prueba"] = mot_test(mS["mot"])

res = []; AGG = {}; MOT = []
for f in fichas:
    r, S = evaluate(f, pool)
    if hasattr(f, "tipo"):
        r["tipo"] = f.tipo
    res.append(r)
    for k, x in S.items():
        if k == "mot":
            MOT += x
        else:
            AGG[k] = AGG.get(k, 0) + x

# BH por prueba (familias separadas)
TESTS = {"T1": ("T1", "p"), "T2": ("T2", "p"), "T3": ("T3", "p"), "T4": ("T4", "p"),
         "T1j": ("T1", "p_j"), "T2n1": ("T2", "p_n1"), "T3int": ("T3", "p_int")}
resumen = {}
for name, (blk, key) in TESTS.items():
    el = [r for r in res if blk in r]
    ps = np.array([r[blk][key] for r in el])
    qs = bh(ps) if len(ps) else ps
    for r, qi in zip(el, qs):
        r[blk]["q_" + key] = float(qi)
    resumen[name] = {"evaluables": len(el), "p_lt_05": int((ps < 0.05).sum()), "esperadas_p05": 0.05 * len(el),
                     "sig_bh": int((qs < 0.05).sum()), "quipus_bh": len({r["qu"] for r, qi in zip(el, qs) if qi < 0.05})}
for r in res:
    ok = [(t in r and r[t]["q_p"] < 0.05) for t in ("T1", "T2", "T3", "T4")]
    r["pasa"] = [bool(x) for x in ok]; r["n_pasa"] = int(sum(ok))
resumen["pasan_4"] = int(sum(r["n_pasa"] == 4 for r in res)); resumen["pasan_3"] = int(sum(r["n_pasa"] >= 3 for r in res))
resumen["pasan_T1_y_T4"] = int(sum(r["pasa"][0] and r["pasa"][3] for r in res))
elS = [r for r in res if "T1" in r and "p_sitio" in r["T1"]]
if elS:
    pS = np.array([r["T1"]["p_sitio"] for r in elS]); qS = bh(pS)
    resumen["T1_sitio"] = {"evaluables": len(elS), "p_lt_05": int((pS < 0.05).sum()), "sig_bh": int((qS < 0.05).sum()),
                           "de_ellas_bh_en_T1": int(sum(r["pasa"][0] for r in elS)),
                           "bh_en_ambos": int(sum(r["pasa"][0] and qi < 0.05 for r, qi in zip(elS, qS)))}


def agg1(M, j=0):
    return {"real": float(M[0, j]), "azar": float(M[1:, j].mean()), "p": pval(M[:, j])}


agregado = {}
for k in ("T1", "T1j", "T1s"):
    if k in AGG:
        agregado[k] = agg1(AGG[k])
if "T3" in AGG:
    agregado["T3"] = agg1(AGG["T3"], 0); agregado["T3_int"] = agg1(AGG["T3"], 1); agregado["T3_dec"] = agg1(AGG["T3"], 2)
razones = {}
for k in ("T2nv", "T2n1"):
    M = AGG[k]; rs = M[:, :9].sum(1)
    agregado[k] = {"RS": {"real": float(rs[0]), "azar": float(rs[1:].mean()), "p": pval(rs)},
                   "pares_desiguales": {"real": float(M[0, 9]), "azar": float(M[1:, 9].mean())}}
    razones[k] = {RNAMES[j]: {**agg1(M, j), "factor": float(M[0, j] / max(M[1:, j].mean(), 1e-9))} for j in range(9)}
    sh = M[:, 0] / np.maximum(rs, 1)
    agregado[k]["cuota_2a1"] = {"real": float(sh[0]), "azar": float(sh[1:].mean()), "p_sup": pval(sh),
                                "p_inf": pval(-sh)}
motivos = {t: mot_test([x for x in MOT if t == "todos" or x["tipo"] == t]) for t in ("AABB", "ABAB", "CAB", "todos")
           if any(t == "todos" or x["tipo"] == t for x in MOT)}

el4 = [r for r in res if "T4" in r]
k4, m4 = sum(r["T4"]["k"] for r in el4), sum(r["T4"]["m"] for r in el4)
agregado["T4"] = {"valores_ge10": m4, "mult10": k4, "frac": k4 / max(m4, 1), "p0": P0,
                  "frac_mediana_ficha": float(np.median([r["T4"]["frac"] for r in el4])) if el4 else None}
sitios = {}
for r in res:
    if not r.get("casa"):
        continue
    d = sitios.setdefault(r["proc"], {"fichas": 0, "quipus": set(), "m10": 0, "k10": 0, "k5": 0, "K": 0, "lead1": 0,
                                      "T1": 0, "T2": 0, "T3": 0, "T4": 0, "z": [], "elT1": 0, "elT4": 0})
    d["fichas"] += 1; d["quipus"].add(r["qu"])
    for k in ("m10", "k10", "k5", "K", "lead1"):
        d[k] += r[k]
    for j, k in enumerate(("T1", "T2", "T3", "T4")):
        d[k] += r["pasa"][j]
    d["elT1"] += "T1" in r; d["elT4"] += "T4" in r
    if "T1" in r:
        d["z"].append(r["T1"]["z"])
por_sitio = {}
for k, d in sorted(sitios.items(), key=lambda kv: -kv[1]["fichas"]):
    if d["fichas"] < 5:
        continue
    por_sitio[k] = {"fichas": d["fichas"], "quipus": len(d["quipus"]), "eval_T1": d["elT1"], "eval_T4": d["elT4"],
                    "frac_mult10": d["k10"] / max(d["m10"], 1), "frac_mult5": d["k5"] / max(d["m10"], 1),
                    "frac_primer_digito_1": d["lead1"] / max(d["K"], 1),
                    "z_T1_mediana": float(np.median(d["z"])) if d["z"] else None,
                    "bh": {t: int(d[t]) for t in ("T1", "T2", "T3", "T4")}}

zkey = lambda r: r["T1"]["z"] if "T1" in r else -9.0  # noqa: E731
orden = sorted([r for r in res if r["n_pasa"] > 0], key=lambda r: (-r["n_pasa"], -zkey(r)))
seen, top = set(), []
for r in orden:
    if r["qu"] not in seen:
        seen.add(r["qu"]); top.append(r)

casa = [r for r in res if r.get("casa")]
out = {"B": B, "seed": a.seed, "sintetico": a.sint, "fichas_total": len(fichas), "pool": int(len(pool.v)),
       "valores_no_enteros_descartados": no_enteros, "fichas_casa": len(casa),
       "valores_distintos": int(sum(r["K"] for r in casa)), "fijos_total": int(sum(r.get("fijos", 0) for r in casa)),
       "valores_distintos_ge10": int(sum(r["m10"] for r in casa)),
       "fijos_ge10": int(sum(r.get("fijos_ge10", 0) for r in casa)),
       "modelo": modelo, "resumen": resumen,
       "agregado": agregado, "razones": razones, "motivos": motivos, "por_sitio": por_sitio,
       "top": top[:15], "segundos": round(time.time() - t0, 1), "fichas": res}
if a.sint:
    for t in ("conteo", "cuota"):
        el = [r for r in res if r.get("tipo") == t]
        out["sint_" + t] = {name: {"n": sum(blk in r for r in el),
                                   "p_lt_05": sum(blk in r and r[blk][key] < 0.05 for r in el),
                                   "bh": sum(blk in r and r[blk]["q_" + key] < 0.05 for r in el)}
                            for name, (blk, key) in TESTS.items()}
pathlib.Path(a.out).parent.mkdir(parents=True, exist_ok=True)
json.dump(out, open(a.out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
show = {k: out[k] for k in out if k not in ("fichas", "top", "por_sitio", "razones")}
print(json.dumps(show, ensure_ascii=True, indent=None))
print("--- razones")
for k, d in razones.items():
    print(k, " | ".join(f"{n} {x['real']:.0f}/{x['azar']:.1f} x{x['factor']:.2f} p{x['p']:.3f}" for n, x in d.items()))
print("--- por sitio")
for k, v in por_sitio.items():
    z = v["z_T1_mediana"]
    print(f"{k[:34]:34s} f {v['fichas']:3d} qu {v['quipus']:3d} m10 {v['frac_mult10']:.2f} m5 {v['frac_mult5']:.2f} "
          f"d1 {v['frac_primer_digito_1']:.2f} zT1 {z if z is None else round(z, 2)} bh {v['bh']}".encode("ascii", "replace").decode())
print("--- top")
for r in out["top"]:
    print(r["qu"], r["kh"], r["proc"][:26].encode("ascii", "replace").decode(), "n", r["n"], "K", r["K"], "pasa", r["pasa"],
          "T1", {k: round(v, 3) for k, v in r.get("T1", {}).items()},
          "T2", {k: round(v, 3) for k, v in r.get("T2", {}).items()},
          "T3", {k: round(v, 3) for k, v in r.get("T3", {}).items()},
          "T4", {k: round(v, 3) for k, v in r.get("T4", {}).items()})
