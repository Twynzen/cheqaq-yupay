"""COLOR-LEXICO (lab, pre-registro en lab/color_lexico_prereg.md). Solo agregados y codigos de quipu.
uso: python -I scripts/lab_color_lexico.py DB MODELO.csv OUT.json [--B 999] [--seed 20261130]
     python -I scripts/lab_color_lexico.py --sintetico nulo|grupos|lexico   (sin corpus, para depurar)
     python -I scripts/lab_color_lexico.py --solo-modelo MODELO.csv
"""
import argparse, csv, json, pathlib, sqlite3, sys, time
from types import SimpleNamespace
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))
import numpy as np  # noqa: E402
from scipy.stats import rankdata  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("db", nargs="?"); ap.add_argument("modelo", nargs="?"); ap.add_argument("out", nargs="?")
ap.add_argument("--B", type=int, default=999); ap.add_argument("--seed", type=int, default=20261130)
ap.add_argument("--sintetico", default=None); ap.add_argument("--solo-modelo", default=None)
a = ap.parse_args()
rng = np.random.default_rng(a.seed)
B = a.B
MODEL_GROUPS = [(1, 2), (3, 6), (7, 12), (13, 21), (22, 24), (25, 25), (26, 26)]
pval = lambda obs, null: float(((np.asarray(null) >= obs - 1e-12).sum() + 1) / (len(null) + 1))  # noqa: E731


def bh(ps):
    ps = np.asarray(ps, float); m = len(ps); q = np.empty(m); prev = 1.0
    order = np.argsort(ps)
    for rank in range(m, 0, -1):
        i = order[rank - 1]; prev = min(prev, ps[i] * m / rank); q[i] = prev
    return q


def casa(f):
    return int(np.isfinite(f.valor).sum()) >= 10 and len(set(f.grupo.tolist()) - {""}) >= 2


def utiles(f):
    """Cuerdas utiles: valor finito y color. Devuelve rangos, codigos de color (str) y grupos (str)."""
    u = np.isfinite(f.valor) & (f.color != "")
    v = f.valor[u]
    return (rankdata(v) if len(v) else v), v, f.color[u], f.grupo[u]


def onehot(labels):
    names, inv = np.unique(labels, return_inverse=True)
    H = np.zeros((len(labels), len(names))); H[np.arange(len(labels)), inv] = 1.0
    return names, H, H.sum(0)


def eta2(R, H, cnt):
    n = R.shape[1]; mean = (n + 1) / 2
    sst = ((R[0] - mean) ** 2).sum()
    ssb = ((R @ H) ** 2 / cnt).sum(1) - n * mean ** 2
    return ssb / sst


def perm_libre(n):
    return np.argsort(rng.random((B, n)), axis=1)


def perm_en_grupos(g):
    """Permutaciones (B, n) que solo mueven cuerdas dentro de su grupo resuelto; '' queda fija."""
    n = len(g)
    _, gid = np.unique(g, return_inverse=True)
    gid = gid.astype(float)
    libres = np.where(g == "")[0]
    gid[libres] = gid.max() + 1 + np.arange(len(libres))
    order = np.argsort(gid[None, :] + rng.random((B, n)), axis=1)
    base = np.argsort(gid, kind="stable")
    P = np.empty((B, n), np.int64); P[:, base] = order
    return P


# ---------- T1
def t1(f):
    r, v, c, g = utiles(f)
    if len(r) < 10 or len(np.unique(v)) < 2:
        return None
    names, H, cnt = onehot(c)
    if (cnt >= 2).sum() < 2:
        return None
    EA = eta2(np.vstack([r[None], r[perm_libre(len(r))]]), H, cnt)
    out = {"n_util": int(len(r)), "codigos": int(len(names)), "eta2": float(EA[0]),
           "eta2_nuloA": float(EA[1:].mean()), "pA": pval(EA[0], EA[1:])}
    nmix = 0
    for x in sorted(set(g.tolist()) - {""}):
        ix = g == x
        if len(np.unique(c[ix])) >= 2 and len(np.unique(v[ix])) >= 2:
            nmix += int(ix.sum())
    EB = None
    if nmix >= 10:
        EB = eta2(np.vstack([r[None], r[perm_en_grupos(g)]]), H, cnt)
        out.update(n_mixto=nmix, eta2_nuloB=float(EB[1:].mean()), pB=pval(EB[0], EB[1:]))
    return out, EA, EB


# ---------- T2
def puntuar(f):
    """Puntuacion por codigo (>=2 cuerdas utiles): media del rango normalizado. Con nulos V y L."""
    r, v, c, g = utiles(f)
    if len(r) == 0:
        return None
    names, H, cnt = onehot(c)
    keep = cnt >= 2
    if keep.sum() < 3:
        return None
    Hk = H[:, keep] / cnt[keep] / len(r)
    real = r @ Hk
    V = r[perm_libre(len(r))] @ Hk
    L = real[np.argsort(rng.random((B, len(real))), axis=1)]
    return names[keep].tolist(), real, V, L


def corr_pares(X, M, n):
    Sx = X @ M.T; Sxy = X @ X.T; Sxx = (X * X) @ M.T
    with np.errstate(divide="ignore", invalid="ignore"):
        cov = Sxy - Sx * Sx.T / n
        vx = Sxx - Sx ** 2 / n
        den = np.sqrt(np.clip(vx, 0, None) * np.clip(vx.T, 0, None))
        r = np.where(den > 1e-12, cov / np.where(den > 1e-12, den, 1), 0.0)
    return np.clip(r, -1, 1)


def t2(fichas, proc, modelo):
    items = []
    for f in fichas:
        s = proc.get(f.qu) or ""
        if not s or not casa(f):
            continue
        p = puntuar(f)
        if p:
            items.append((f, s, p))
    if len(items) < 2:
        return {"fichas": len(items)}
    codes = sorted({c for _, _, p in items for c in p[0]}); cix = {c: i for i, c in enumerate(codes)}
    F, K = len(items), len(codes)
    rows = np.concatenate([np.full(len(p[0]), i) for i, (_, _, p) in enumerate(items)])
    cols = np.concatenate([[cix[c] for c in p[0]] for _, _, p in items])
    real = np.concatenate([p[1] for _, _, p in items])
    NV = np.concatenate([p[2] for _, _, p in items], axis=1)
    NL = np.concatenate([p[3] for _, _, p in items], axis=1)
    M = np.zeros((F, K)); M[rows, cols] = 1.0
    n = M @ M.T
    qus = np.array([f.qu for f, _, _ in items]); sites = np.array([s for _, s, _ in items])
    iu, ju = np.triu_indices(F, 1)
    ok = (n[iu, ju] >= 3) & (qus[iu] != qus[ju])
    iu, ju = iu[ok], ju[ok]
    same = sites[iu] == sites[ju]
    snames, sid = np.unique(sites, return_inverse=True)
    pair_site = sid[iu][same]
    dom = np.bincount(pair_site, minlength=len(snames)).argmax() if same.any() else -1  # POSTERIOR
    sin_dom = same & (sid[iu] != dom)

    def stats(vals):
        X = np.zeros((F, K)); X[rows, cols] = vals
        r = corr_pares(X, M, np.where(n > 0, n, 1))[iu, ju]
        per = np.bincount(pair_site, weights=r[same], minlength=len(snames))
        stats.sd = r[sin_dom].mean() if sin_dom.any() else np.nan  # POSTERIOR
        return r, r[same].mean() if same.any() else np.nan, r[~same].mean() if (~same).any() else np.nan, per

    r_real, Rs, Rd, per = stats(real)
    Rsd = stats.sd; nul_sd = {"L": np.empty(B), "V": np.empty(B)}
    nul = {}
    for name, N in (("L", NL), ("V", NV)):
        S = np.empty(B); Dd = np.empty(B); P = np.empty((B, len(snames)))
        for b in range(B):
            _, S[b], Dd[b], P[b] = stats(N[b]); nul_sd[name][b] = stats.sd
        nul[name] = (S, Dd, P)
    # nulo S: permutar procedencias entre quipus
    uq, qid = np.unique(qus, return_inverse=True)
    site_q = np.array([sid[np.where(qid == k)[0][0]] for k in range(len(uq))])
    DS = np.empty(B)
    for b in range(B):
        sp = rng.permutation(site_q)
        sm = sp[qid[iu]] == sp[qid[ju]]
        DS[b] = r_real[sm].mean() - r_real[~sm].mean() if sm.any() and (~sm).any() else 0.0
    npairs = np.bincount(pair_site, minlength=len(snames))
    nq_site = np.array([len(set(qus[sid == k])) for k in range(len(snames))])
    sit = []
    for k in np.where((npairs >= 10) & (nq_site >= 3))[0]:
        o = per[k] / npairs[k]
        sit.append({"sitio": str(snames[k]), "quipus": int(nq_site[k]), "fichas": int((sid == k).sum()),
                    "pares": int(npairs[k]), "r_medio": float(o),
                    "nulo_L": float(nul["L"][2][:, k].mean() / npairs[k]), "pL": pval(o, nul["L"][2][:, k] / npairs[k]),
                    "nulo_V": float(nul["V"][2][:, k].mean() / npairs[k]), "pV": pval(o, nul["V"][2][:, k] / npairs[k])})
    if sit:
        for d, q in zip(sit, bh([d["pL"] for d in sit])):
            d["qL"] = float(q); d["pasa"] = bool(q < 0.05 and d["pV"] < 0.05)
    sit.sort(key=lambda d: (d["pL"], -d["r_medio"]))
    # pares de quipus mas alineados dentro de sitios (solo codigos de quipu y r)
    out = {"fichas": F, "quipus": int(len(uq)), "codigos": K, "pares_mismo": int(same.sum()),
           "pares_distinto": int((~same).sum()), "frac_r_pos_mismo": float((r_real[same] > 0).mean()) if same.any() else None,
           "R_mismo": float(Rs), "R_distinto": float(Rd), "D": float(Rs - Rd),
           "R_mismo_nulo_L": float(nul["L"][0].mean()), "p_mismo_L": pval(Rs, nul["L"][0]),
           "R_mismo_nulo_V": float(nul["V"][0].mean()), "p_mismo_V": pval(Rs, nul["V"][0]),
           "R_distinto_nulo_L": float(nul["L"][1].mean()), "p_distinto_L": pval(Rd, nul["L"][1]),
           "R_distinto_nulo_V": float(nul["V"][1].mean()), "p_distinto_V": pval(Rd, nul["V"][1]),
           "D_nulo_S": float(DS.mean()), "p_D_S": pval(Rs - Rd, DS),
           "sitios_evaluables": len(sit), "sitios_pasan": int(sum(d.get("pasa", False) for d in sit)), "sitios": sit}
    # POSTERIOR (anadido tras ver el corpus): sin el sitio dominante, y quipus que mas aportan en el
    if dom >= 0:
        dm = same & (sid[iu] == dom); nqd = len(uq)
        sr = np.bincount(qid[iu][dm], weights=r_real[dm], minlength=nqd) + np.bincount(qid[ju][dm], weights=r_real[dm], minlength=nqd)
        cn = np.bincount(qid[iu][dm], minlength=nqd) + np.bincount(qid[ju][dm], minlength=nqd)
        cand = [(sr[k] / cn[k], int(cn[k]), str(uq[k])) for k in range(nqd) if cn[k] >= 8]
        cand.sort(reverse=True)
        out["posterior"] = {"sitio_dominante": str(snames[dom]), "pares_sin_dominante": int(sin_dom.sum()),
                            "R_mismo_sin_dominante": float(Rsd), "p_L": pval(Rsd, nul_sd["L"]), "p_V": pval(Rsd, nul_sd["V"]),
                            "frac_r_pos_dominante": float((r_real[dm] > 0).mean()),
                            "r_mediano_dominante": float(np.median(r_real[dm])),
                            "quipus_dominante_con_8_pares": len(cand),
                            "quipus_con_r_medio_pos": int(sum(c[0] > 0 for c in cand)),
                            "top_quipus": [{"qu": c[2], "pares": c[1], "r_medio": float(c[0])} for c in cand[:5]]}
    # control: modelo frente al corpus (nulo V sobre el modelo)
    if modelo is not None:
        pm = puntuar(modelo)
        if pm:
            mc = {c: i for i, c in enumerate(pm[0])}
            tot = np.zeros(B + 1); k = 0
            allm = np.vstack([pm[1][None], pm[2]])
            for _, _, p in items:
                sh = [c for c in p[0] if c in mc]
                if len(sh) < 3:
                    continue
                y = np.array([p[1][p[0].index(c)] for c in sh]); x = allm[:, [mc[c] for c in sh]]
                yc = y - y.mean(); xc = x - x.mean(1, keepdims=True)
                den = np.sqrt((xc ** 2).sum(1) * (yc ** 2).sum())
                tot += np.where(den > 1e-12, (xc @ yc) / np.where(den > 1e-12, den, 1), 0.0); k += 1
            out["modelo_vs_corpus"] = {"codigos_modelo": pm[0], "fichas_comparables": k,
                                       "r_medio": float(tot[0] / k) if k else None,
                                       "nulo_V": float(tot[1:].mean() / k) if k else None,
                                       "p": pval(tot[0], tot[1:]) if k else None}
    return out


# ---------- T3
def t3_grupos(f):
    r, v, c, g = utiles(f)
    out = []
    for x in sorted(set(g.tolist()) - {""}):
        ix = g == x; m = int(ix.sum())
        if m < 3:
            continue
        names, cnt = np.unique(c[ix], return_counts=True)
        if len(names) != 2 or cnt.min() != 1 or cnt.max() < 2:
            continue
        vv = v[ix]; odd = c[ix] == names[np.argmin(cnt)]
        vo, rest = vv[odd][0], vv[~odd]
        umax = (vv == vv.max()).sum() == 1; umin = (vv == vv.min()).sum() == 1
        out.append((m, bool(vo > rest.max()), 1 / m if umax else 0.0, bool(vo < rest.min()), 1 / m if umin else 0.0))
    return out


def t3_resumen(G):
    if not G:
        return {"grupos": 0}
    G = np.array(G, float)
    sim = lambda p: (rng.random((B, len(p))) < p).sum(1)  # noqa: E731
    nmax, nmin = sim(G[:, 2]), sim(G[:, 4])
    return {"grupos": int(len(G)), "max_real": int(G[:, 1].sum()), "max_azar": float(G[:, 2].sum()),
            "p_max": pval(G[:, 1].sum(), nmax), "min_real": int(G[:, 3].sum()), "min_azar": float(G[:, 4].sum()),
            "p_min": pval(G[:, 3].sum(), nmin)}


# ---------- datos
def cargar_modelo(path):
    rows = [r for r in csv.DictReader(open(path, encoding="utf-8-sig")) if "." not in r["cuerda"]]
    g = [next(str(i) for i, (lo, hi) in enumerate(MODEL_GROUPS) if lo <= int(r["cuerda"]) <= hi) for r in rows]
    return SimpleNamespace(qu="QU10001", kh="modelo", valor=np.array([float(r["valor"]) for r in rows]),
                           color=np.array([r["color_ascher"] for r in rows]), grupo=np.array(g))


def sintetico(modo, nsit=6, nq=8):
    """nulo: valores iid. grupos: el grupo fija nivel y color, sin lexico. lexico: cada sitio fija un nivel por color."""
    pal = np.array(["c%d" % i for i in range(8)])
    fichas, proc = [], {}
    for s in range(nsit):
        lex = rng.normal(0, 1.0, len(pal))
        for k in range(nq):
            qu = "S%dQ%d" % (s, k); proc[qu] = "sitio%d" % s
            ng = int(rng.integers(4, 9)); val, col, grp = [], [], []
            for j in range(ng):
                m = int(rng.integers(4, 9)); cg = rng.choice(pal[:6], 2, replace=False)
                cc = np.where(rng.random(m) < 0.75, cg[0], cg[1])
                ci = np.array([int(x[1:]) for x in cc])
                mu = {"nulo": np.zeros(m), "grupos": np.full(m, rng.normal(0, 1.0)), "lexico": lex[ci]}[modo]
                val += np.round(np.exp(3 + mu + rng.normal(0, 0.6, m))).tolist(); col += cc.tolist(); grp += ["g%d" % j] * m
            val = np.array(val); val[rng.random(len(val)) < 0.05] = np.nan
            fichas.append(SimpleNamespace(qu=qu, kh="k", valor=val, color=np.array(col), grupo=np.array(grp)))
    return fichas, proc


def analizar(fichas, proc, modelo):
    res, AGA, AGB, nB = [], np.zeros(B + 1), np.zeros(B + 1), 0
    G3, g3_site, g3_qu = [], {}, {}
    for f in fichas:
        if not casa(f):
            continue
        s = proc.get(f.qu) or "sin procedencia"
        gg = t3_grupos(f)
        G3 += gg; g3_site.setdefault(s, []).extend(gg)
        if gg:
            d = g3_qu.setdefault(f.qu, {"qu": f.qu, "proc": s, "grupos": 0, "max": 0, "azar": 0.0})
            d["grupos"] += len(gg); d["max"] += sum(x[1] for x in gg); d["azar"] += sum(x[2] for x in gg)
        t = t1(f)
        if t is None:
            continue
        r, EA, EB = t
        r.update(qu=f.qu, kh=f.kh, proc=s); res.append(r); AGA += EA
        if EB is not None:
            AGB += EB; nB += 1
    out = {"fichas_casa": int(sum(casa(f) for f in fichas))}
    if res:
        for r, q in zip(res, bh([r["pA"] for r in res])):
            r["qA"] = float(q)
        rb = [r for r in res if "pB" in r]
        for r, q in zip(rb, bh([r["pB"] for r in rb]) if rb else []):
            r["qB"] = float(q)
        sigA = [r for r in res if r["qA"] < 0.05]; sigB = [r for r in rb if r["qB"] < 0.05]
        por = {}
        for r in res:
            d = por.setdefault(r["proc"], {"fichas_A": 0, "sig_A": 0, "fichas_B": 0, "sig_B": 0})
            d["fichas_A"] += 1; d["sig_A"] += r["qA"] < 0.05
            if "pB" in r:
                d["fichas_B"] += 1; d["sig_B"] += r["qB"] < 0.05
        out["T1"] = {"A": {"fichas": len(res), "sig_bh": len(sigA), "quipus_sig": len({r["qu"] for r in sigA}),
                           "p_lt_05": int(sum(r["pA"] < 0.05 for r in res)), "esperadas_p05": 0.05 * len(res),
                           "suma_eta2": float(AGA[0]), "suma_eta2_azar": float(AGA[1:].mean()), "p": pval(AGA[0], AGA[1:]),
                           "eta2_mediana": float(np.median([r["eta2"] for r in res])),
                           "eta2_nulo_mediana": float(np.median([r["eta2_nuloA"] for r in res]))},
                     "B": {"fichas": nB, "sig_bh": len(sigB), "quipus_sig": len({r["qu"] for r in sigB}),
                           "p_lt_05": int(sum(r["pB"] < 0.05 for r in rb)), "esperadas_p05": 0.05 * nB,
                           "suma_eta2": float(sum(r["eta2"] for r in rb)), "suma_eta2_azar": float(AGB[1:].mean()),
                           "p": pval(AGB[0], AGB[1:]) if nB else None},
                     "por_procedencia": {k: {kk: int(vv) for kk, vv in v.items()} for k, v in
                                         sorted(por.items(), key=lambda kv: -kv[1]["sig_B"]) if v["sig_B"] > 0 or v["fichas_A"] >= 15},
                     "top_B": sorted(sigB, key=lambda r: (r["pB"], -(r["eta2"] - r["eta2_nuloB"])))[:15],
                     "fichas": res}
    out["T2"] = t2(fichas, proc, modelo)
    out["T3"] = {"total": t3_resumen(G3),
                 "por_procedencia": {k: t3_resumen(v) for k, v in sorted(g3_site.items(), key=lambda kv: -len(kv[1])) if len(v) >= 20},
                 "top_quipus": sorted(g3_qu.values(), key=lambda d: -(d["max"] - d["azar"]))[:10]}
    return out


# ---------- POSTERIOR 2: control del puesto dentro del grupo (T1-C y T1-D)
def eta2g(X, H, cnt):
    n = X.shape[1]; mean = X.mean(1)
    sst = ((X - mean[:, None]) ** 2).sum(1)
    ssb = ((X @ H) ** 2 / cnt).sum(1) - n * mean ** 2
    return np.where(sst > 1e-12, ssb / np.where(sst > 1e-12, sst, 1), 0.0)


def t1cd(f):
    u = np.isfinite(f.valor) & (f.color != "")
    puesto = np.zeros(len(f.valor), int); cont = {}
    for i, x in enumerate(f.grupo.tolist()):
        if x != "":
            cont[x] = cont.get(x, 0) + 1; puesto[i] = cont[x]
    v, c, g, po = f.valor[u], f.color[u], f.grupo[u], puesto[u]
    r = rankdata(v)
    nst = 0
    for x in np.unique(po[po > 0]):
        ix = po == x
        if ix.sum() >= 2 and len(np.unique(c[ix])) >= 2 and len(np.unique(v[ix])) >= 2:
            nst += int(ix.sum())
    if nst < 10:
        return None
    lab = np.array([str(x) if x > 0 else "" for x in po])
    names, H, cnt = onehot(c)
    EC = eta2(np.vstack([r[None], r[perm_en_grupos(lab)]]), H, cnt)
    k = g != ""
    rc = r[k].copy()
    for x in np.unique(g[k]):
        ix = g[k] == x; rc[ix] -= rc[ix].mean()
    _, Hk, ck = onehot(c[k])
    _, Gk, cg = onehot(g[k])
    XD = np.vstack([rc[None], rc[perm_en_grupos(lab[k])]])
    XD = XD - ((XD @ Gk) / cg) @ Gk.T  # enmienda: recentrar por grupo tras barajar
    ED = eta2g(XD, Hk, ck)
    return {"n_puesto": nst, "eta2C": float(EC[0]), "eta2C_nulo": float(EC[1:].mean()), "pC": pval(EC[0], EC[1:]),
            "eta2D": float(ED[0]), "eta2D_nulo": float(ED[1:].mean()), "pD": pval(ED[0], ED[1:])}, EC, ED


def posterior2(fichas, proc, t1res):
    global rng
    rng = np.random.default_rng(20261131)
    elig = {(r["qu"], r["kh"]): r for r in t1res}
    res, AC, AD = [], np.zeros(B + 1), np.zeros(B + 1)
    for f in fichas:
        if (f.qu, f.kh) not in elig:
            continue
        t = t1cd(f)
        if t is None:
            continue
        r, EC, ED = t
        r.update(qu=f.qu, kh=f.kh, proc=proc.get(f.qu) or "sin procedencia", qB=elig[(f.qu, f.kh)].get("qB"))
        res.append(r); AC += EC; AD += ED
    out = {"fichas_T1": len(t1res), "fichas": len(res), "caen": len(t1res) - len(res)}
    for k, AG in (("C", AC), ("D", AD)):
        for r, q in zip(res, bh([r["p" + k] for r in res])):
            r["q" + k] = float(q)
        out[k] = {"suma_eta2": float(AG[0]), "suma_eta2_azar": float(AG[1:].mean()), "p": pval(AG[0], AG[1:]),
                  "p_lt_05": int(sum(r["p" + k] < 0.05 for r in res)), "esperadas_p05": 0.05 * len(res),
                  "sig_bh": int(sum(r["q" + k] < 0.05 for r in res))}
    sb = [r for r in res if r["qB"] is not None and r["qB"] < 0.05]
    out["de_las_B"] = {"sig_B_total": int(sum(1 for r in t1res if r.get("qB", 1) < 0.05)), "evaluables_D": len(sb),
                       "pasan_D": int(sum(r["qD"] < 0.05 for r in sb)), "pasan_C": int(sum(r["qC"] < 0.05 for r in sb)),
                       "p_D_lt_05": int(sum(r["pD"] < 0.05 for r in sb))}
    both = sorted([r for r in sb if r["qD"] < 0.05], key=lambda r: -(r["eta2D"] - r["eta2D_nulo"]))
    por = {}
    for r in res:
        if r["qD"] < 0.05:
            por[r["proc"]] = por.get(r["proc"], 0) + 1
    out["sig_D_por_procedencia"] = dict(sorted(por.items(), key=lambda kv: -kv[1]))
    out["top_B_y_D"] = both[:8]; out["fichas_detalle"] = res
    return out


def control_modelo(m):
    t = t1(m)
    out = {"T1": t[0] if t else None, "T3": t3_resumen(t3_grupos(m)), "casa": casa(m)}
    return out


def resumen(out):
    slim = json.loads(json.dumps(out))
    if "T1" in slim:
        slim["T1"].pop("fichas", None); slim["T1"].pop("top_B", None)
    slim.get("posterior2", {}).pop("fichas_detalle", None)
    print(json.dumps(slim, ensure_ascii=False, indent=1))
    for r in out.get("T1", {}).get("top_B", []):
        print("topB", r["qu"], r["kh"], r["proc"][:28], "n", r["n_util"], "mix", r["n_mixto"], "cod", r["codigos"],
              "eta2 %.3f azarB %.3f pB %.3f qB %.3f qA %.3f" % (r["eta2"], r["eta2_nuloB"], r["pB"], r["qB"], r["qA"]))


t0 = time.time()
if a.sintetico:
    fichas, proc = sintetico(a.sintetico)
    o = analizar(fichas, proc, None); o["posterior2"] = posterior2(fichas, proc, o["T1"]["fichas"]); resumen(o)
elif a.solo_modelo:
    print(json.dumps(control_modelo(cargar_modelo(a.solo_modelo)), ensure_ascii=False, indent=1))
else:
    from quipu.data import load_fichas  # noqa: E402
    modelo = cargar_modelo(a.modelo)
    cm = control_modelo(modelo)
    c = sqlite3.connect(f"file:{a.db}?mode=ro", uri=True)
    proc = dict(c.execute("select codigo_qu, procedencia from quipus"))
    todas = load_fichas(a.db)
    out = {"B": B, "seed": a.seed, "fichas_total": len(todas), "modelo": cm}
    out.update(analizar(todas, proc, modelo))
    out["posterior2"] = posterior2(todas, proc, out.get("T1", {}).get("fichas", []))
    cd = t1cd(modelo)  # despues de todo, para no mover la secuencia aleatoria de T1-T3
    out["posterior2"]["modelo"] = cd[0] if cd else "no elegible"
    out["segundos"] = round(time.time() - t0, 1)
    pathlib.Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    json.dump(out, open(a.out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    resumen(out)
print("segundos", round(time.time() - t0, 1), file=sys.stderr)
