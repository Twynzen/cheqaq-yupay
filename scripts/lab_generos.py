"""Linea GENEROS (lab): vector de rasgos por ficha, tipologia por reglas y pregunta color-sin-numero.
Reglas en lab/generos_prereg.md. Solo agregados, p-valores y codigos de quipu.

uso: python -I scripts/lab_generos.py modelo    MODELO.csv
     python -I scripts/lab_generos.py sintetico
     python -I scripts/lab_generos.py corpus    DB MODELO.csv OUT.json

Los estadisticos REP, SUB, COL y los motivos AABB, ABAB, CAB replican las definiciones de
scripts/huanuco.py y scripts/motivos.py (esos scripts ejecutan al importarse, por eso se copian aqui).
F1 usa quipu.relations.sum_cord_matrix y el nulo N1 de quipu.nulls.permute.
"""
import argparse, csv, json, pathlib, sqlite3, sys, time
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))
import numpy as np  # noqa: E402
from quipu.relations import sum_cord_matrix  # noqa: E402
from quipu.nulls import permute  # noqa: E402

B = 999
SEED = 20261130
MODEL_GROUPS = [(1, 2), (3, 6), (7, 12), (13, 21), (22, 24), (25, 25), (26, 26)]
NUM = ["F1", "GTOT", "REP", "SUB", "AABB", "ABAB", "CAB", "MAG"]
COLF = ["COL", "CGRP", "BAND", "SERI"]
N2F = ["F1n2", "GTOTn2", "REPn2", "AABBn2", "ABABn2", "CABn2"]  # mismos estadisticos, nulo N2 (dentro de grupo)
FEATS = NUM + N2F + COLF
ZFEATS = NUM + ["F1n2", "GTOTn2"] + COLF  # vector para clustering
FAM = {"A": ["F1n2", "GTOTn2"], "R": ["REP", "SUB", "AABB", "ABAB", "CAB"], "M": ["MAG"], "N": NUM, "C": COLF,
       "R2": ["REPn2", "AABBn2", "ABABn2", "CABn2"]}
GENEROS = ["A_aritmetica", "H_planificacion", "G_escalas", "C_tabla_color", "S_sin_estructura"]
ALPHA = 0.05      # positivo: q BH < ALPHA (modelo: p < ALPHA)
P_NEG = 0.20      # negativo numerico estricto: p_N >= P_NEG


# ---------------------------------------------------------------- estadisticos
def layout(grupo):
    g = np.asarray(grupo)
    ok = (g[:-1] != "") & (g[1:] != "")
    same = np.where(ok & (g[:-1] == g[1:]))[0]
    diff = np.where(ok & (g[:-1] != g[1:]))[0]
    allg = [np.where(g == x)[0] for x in dict.fromkeys(g.tolist()) if x != ""]
    if len(g) >= 4:
        w = np.where((g[:-3] != "") & (g[:-3] == g[1:-2]) & (g[:-3] == g[2:-1]) & (g[:-3] == g[3:]))[0]
    else:
        w = np.zeros(0, int)
    G = np.zeros((len(g), max(len(allg), 1)), np.float32)
    for j, ix in enumerate(allg):
        G[ix, j] = 1
    return {"same": same, "diff": diff, "g2": [ix for ix in allg if len(ix) >= 2],
            "g3": [ix for ix in allg if len(ix) >= 3], "w": w, "G": G}


def numeric_stats(V, lay):
    """V (b, n) con NaN. Devuelve (b, 8) en el orden NUM."""
    b = len(V)
    f1 = sum_cord_matrix(V).sum(1)
    gtot = np.zeros(b)
    for ix in lay["g3"]:
        t = V[:, ix]
        s = t.sum(1)
        with np.errstate(invalid="ignore"):
            h1 = (2 * t[:, 0] == s) & ((t[:, 1:] > 0).sum(1) >= 2)
            h2 = (2 * t[:, -1] == s) & ((t[:, :-1] > 0).sum(1) >= 2)
        gtot += (h1 | h2)
    same = lay["same"]
    with np.errstate(invalid="ignore"):
        a_, b_ = V[:, same], V[:, same + 1]
        rep = ((a_ == b_) & (a_ > 0)).sum(1)
        sub = np.zeros(b)
        for ix in lay["g2"]:
            t = V[:, ix].sum(1)
            sub += (np.isfinite(t) & (t > 0) & (np.mod(t, 100) == 0))
        w = lay["w"]
        if len(w):
            v1, v2, v3, v4 = V[:, w], V[:, w + 1], V[:, w + 2], V[:, w + 3]
            ok = (v1 > 0) & (v2 > 0) & (v3 > 0) & (v4 > 0)
            aabb = (ok & (v1 == v2) & (v3 == v4) & (v1 != v3)).sum(1)
            abab = (ok & (v1 == v3) & (v2 == v4) & (v1 != v2)).sum(1)
            cab = (ok & (v1 > v2) & (v2 == v3) & (v3 == v4)).sum(1)
        else:
            aabb = abab = cab = np.zeros(b)
    # MAG: suma de cuadrados entre grupos de los rangos (tipo Kruskal-Wallis)
    known = np.isfinite(V[0])
    G = lay["G"]
    ng = known.astype(np.float32) @ G
    if known.sum() >= 2 and (ng > 0).sum() >= 2:
        u, cnt = np.unique(V[0][known], return_counts=True)
        avg = np.cumsum(cnt) - (cnt - 1) / 2.0
        R = np.zeros(V.shape, np.float32)
        R[:, known] = avg[np.searchsorted(u, V[:, known])] - (known.sum() + 1) / 2.0
        s = R @ G
        mag = (s[:, ng > 0] ** 2 / ng[ng > 0]).sum(1)
        mag = np.round(mag, 3)
    else:
        mag = np.zeros(b)
    return np.stack([f1, gtot, rep, sub, aabb, abab, cab, mag], 1).astype(float)


def color_stats(C, lay):
    """C (b, n) codigos enteros, 0 = sin color. Devuelve (b, 4) en el orden COLF."""
    b, n = C.shape
    same, diff, G = lay["same"], lay["diff"], lay["G"]
    cs, cd = C[:, same], C[:, same + 1]
    col = ((cs == cd) & (cs > 0)).sum(1)
    ds, dd = C[:, diff], C[:, diff + 1]
    col = col + ((ds != dd) & (ds > 0) & (dd > 0)).sum(1)
    kc = (C[0] > 0).astype(np.float32) @ G
    cg = np.zeros(b)
    if (kc > 0).sum() >= 1:
        for k in range(1, int(C.max()) + 1):
            m = (C == k).astype(np.float32) @ G
            cg += (m[:, kc > 0] ** 2 / kc[kc > 0]).sum(1)
    cg = np.round(cg, 3)
    band = ((C[:, :-1] == C[:, 1:]) & (C[:, :-1] > 0)).sum(1)
    seri = np.zeros(b)
    for k in range(2, 9):
        if n > k:
            x = (C[:, :-k] == C[:, k:]) & (C[:, :-k] > 0) & (C[:, 1:n - k + 1] > 0) & (C[:, :-k] != C[:, 1:n - k + 1])
            seri = np.maximum(seri, x.sum(1))
    return np.stack([col, cg, band, seri], 1).astype(float)


def pcols(S):
    """p de cola superior de cada fila respecto de todas las filas (incluida ella), por columna."""
    m = len(S)
    P = np.empty(S.shape)
    for j in range(S.shape[1]):
        srt = np.sort(S[:, j])
        P[:, j] = (m - np.searchsorted(srt, S[:, j], side="left")) / m
    return P


def evaluate(valor, color, grupo, rng):
    valor = np.asarray(valor, float)
    lay = layout(grupo)
    codes = {c: i + 1 for i, c in enumerate(sorted(set(color) - {""}))}
    c = np.array([codes.get(x, 0) for x in color])
    V = np.vstack([valor[None, :], permute(valor, B, rng)])
    Cm = np.tile(c, (B + 1, 1))
    kc = np.where(c > 0)[0]
    if len(kc) >= 2:
        Cm[1:, kc] = rng.permuted(np.tile(c[kc], (B, 1)), axis=1)
    blocks = np.unique(np.asarray(grupo), return_inverse=True)[1]
    V2 = np.vstack([valor[None, :], permute(valor, B, rng, blocks=blocks)])
    S2 = numeric_stats(V2, lay)[:, [0, 1, 2, 4, 5, 6]]
    S = np.hstack([numeric_stats(V, lay), S2, color_stats(Cm, lay)])
    mu, sd = S[1:].mean(0), S[1:].std(0)
    z = np.where(sd > 0, (S[0] - mu) / np.where(sd > 0, sd, 1), 0.0)
    P = pcols(S)
    fam = {}
    for k, names in FAM.items():
        m = P[:, [FEATS.index(x) for x in names]].min(1)
        fam[k] = float((m <= m[0] + 1e-12).mean())
    pos = valor[np.isfinite(valor) & (valor > 0)]
    big = valor[np.isfinite(valor) & (valor >= 10)]
    dec = float((np.mod(pos, 10) == 0).mean()) if len(pos) else None
    zdec = float(((np.mod(big, 10) == 0).sum() - 0.1 * len(big)) / np.sqrt(0.09 * len(big))) if len(big) >= 10 else None
    d1 = float((np.array([int(str(int(x))[0]) for x in pos]) == 1).mean()) if len(pos) else None
    return {"obs": dict(zip(FEATS, S[0].tolist())), "azar": dict(zip(FEATS, mu.round(3).tolist())),
            "z": dict(zip(FEATS, np.round(z, 3).tolist())), "p": dict(zip(FEATS, P[0].tolist())),
            "pf": fam, "DEC": dec, "zDEC": zdec, "D1": d1, "n": int(len(valor)),
            "n_known": int(np.isfinite(valor).sum()), "n_color": int((c > 0).sum()),
            "n_colores": len(codes), "grupos": len(set(grupo) - {""})}


# ---------------------------------------------------------------- reglas
def bh(ps):
    ps = np.asarray(ps, float); m = len(ps); order = np.argsort(ps)
    q = np.empty(m); prev = 1.0
    for rank in range(m, 0, -1):
        i = order[rank - 1]; prev = min(prev, ps[i] * m / rank); q[i] = prev
    return q


def genero(sA, sR, sM, sC):
    """Jerarquia fija. Cada argumento es booleano: familia positiva."""
    if sA:
        return GENEROS[0]
    if sR:
        return GENEROS[1]
    if sM:
        return GENEROS[2]
    if sC:
        return GENEROS[3]
    return GENEROS[4]


def load_model(path):
    rows = [r for r in csv.DictReader(open(path, encoding="utf-8-sig")) if "." not in r["cuerda"]]
    mv = np.array([float(r["valor"]) for r in rows]); mc = [r["color_ascher"] for r in rows]
    mg = [next(str(i) for i, (lo, hi) in enumerate(MODEL_GROUPS) if lo <= int(r["cuerda"]) <= hi) for r in rows]
    return mv, mc, mg


def run_model(path, rng):
    r = evaluate(*load_model(path), rng)
    r["genero"] = genero(*[r["pf"][k] < ALPHA for k in "ARMC"])
    return r


def show(r, tag):
    print(tag, "n", r["n"], "genero", r.get("genero"))
    for f in FEATS:
        print(f"  {f:5s} obs {r['obs'][f]:9.2f} azar {r['azar'][f]:9.2f} z {r['z'][f]:6.2f} p {r['p'][f]:.3f}")
    print("  familias", {k: round(v, 3) for k, v in r["pf"].items()}, "DEC", r["DEC"], "zDEC", r["zDEC"], "D1", r["D1"])


# ---------------------------------------------------------------- sintetico
def synth(kind, rng, n_groups=8):
    v, c, g = [], [], []
    pal = ["a", "b", "c", "d"]
    for gi in range(n_groups):
        size = int(rng.integers(3, 8))
        if kind == "incahuasi":
            parts = rng.integers(1, 60, size - 1).tolist()
            vals = [sum(parts)] + parts
        elif kind == "huanuco":
            base = int(rng.choice([20, 40, 50, 60, 100, 150])); vals = []
            while len(vals) < size:
                x = int(base * rng.choice([1, 1, 2, 3])); vals += [x, x]
            vals = vals[:size]
        elif kind == "escalas":
            vals = (rng.integers(1, 30, size) * (3 ** gi)).tolist()
        else:
            vals = np.round(np.exp(rng.normal(3, 1, size))).tolist()
        if kind == "color":
            cols = [pal[gi % 4]] * size
        elif kind == "seriacion":
            cols = [pal[i % 4] for i in range(size)]
        else:
            cols = rng.choice(pal, size).tolist()
        v += vals; c += cols; g += [str(gi)] * size
    return np.array(v, float), c, g


def run_synth(rng):
    out = {}
    for kind, reps in [("nulo", 200), ("incahuasi", 40), ("huanuco", 40), ("escalas", 40), ("color", 40), ("seriacion", 40)]:
        rs = [evaluate(*synth(kind, rng), rng) for _ in range(reps)]
        fam = {k: float(np.mean([r["pf"][k] < ALPHA for r in rs])) for k in FAM}
        gen = {}
        for r in rs:
            x = genero(*[r["pf"][k] < ALPHA for k in "ARMC"]); gen[x] = gen.get(x, 0) + 1
        neg = float(np.mean([r["pf"]["N"] >= P_NEG for r in rs]))
        out[kind] = {"fichas": reps, "frac_p<0.05": fam, "frac_pN>=0.20": neg, "genero_p<0.05": gen}
        print(kind, json.dumps(out[kind]))
    return out


# ---------------------------------------------------------------- clustering y auxiliares
def ari(a, b):
    a = np.unique(a, return_inverse=True)[1]; b = np.unique(b, return_inverse=True)[1]
    T = np.zeros((a.max() + 1, b.max() + 1)); np.add.at(T, (a, b), 1)
    c2 = lambda x: x * (x - 1) / 2.0  # noqa: E731
    s, ra, rb, n = c2(T).sum(), c2(T.sum(1)).sum(), c2(T.sum(0)).sum(), c2(len(a))
    e = ra * rb / n
    return float((s - e) / ((ra + rb) / 2 - e)) if (ra + rb) / 2 != e else 0.0


def kruskal_perm(x, lab, rng, R=9999):
    from scipy.stats import rankdata
    r = rankdata(x); r = r - r.mean()
    u, inv = np.unique(lab, return_inverse=True)
    cnt = np.bincount(inv).astype(float)
    stat = lambda iv: float((np.bincount(iv, weights=r, minlength=len(u)) ** 2 / cnt).sum())  # noqa: E731
    o = stat(inv)
    k = sum(stat(rng.permutation(inv)) >= o - 1e-9 for _ in range(R))
    return (k + 1) / (R + 1)


def chi2_perm(a, b, rng, R=9999):
    a = np.unique(a, return_inverse=True)[1]; b = np.unique(b, return_inverse=True)[1]

    def stat(bb):
        T = np.zeros((a.max() + 1, b.max() + 1)); np.add.at(T, (a, bb), 1)
        E = T.sum(1, keepdims=True) * T.sum(0, keepdims=True) / T.sum()
        return float(((T - E) ** 2 / E).sum())
    o = stat(b)
    k = sum(stat(rng.permutation(b)) >= o - 1e-9 for _ in range(R))
    n = len(a)
    return o, (k + 1) / (R + 1), float(np.sqrt(o / (n * (min(a.max(), b.max())))))


def run_corpus(db, modelo_csv, out_path, rng):
    from quipu.data import load_fichas
    from scipy.cluster.hierarchy import linkage, fcluster
    from sklearn.cluster import KMeans
    from sklearn.metrics import silhouette_score
    t0 = time.time()
    modelo = run_model(modelo_csv, rng)
    c = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
    proc = dict(c.execute("select codigo_qu, procedencia from quipus"))
    todas = load_fichas(db)
    res = []; motivos_excl = {"valores<10": 0, "grupos<2": 0, "color": 0}
    for f in todas:
        col = f.color.tolist(); grp = f.grupo.tolist()
        ncol = sum(x != "" for x in col)
        if f.n_known < 10:
            motivos_excl["valores<10"] += 1; continue
        if len(set(grp) - {""}) < 2:
            motivos_excl["grupos<2"] += 1; continue
        if ncol < 10 or len(set(col) - {""}) < 2:
            motivos_excl["color"] += 1; continue
        r = evaluate(f.valor, col, grp, rng)
        r.update(qu=f.qu, kh=f.kh, proc=proc.get(f.qu) or "sin procedencia")
        res.append(r)
    m = len(res)
    pf = {k: np.array([r["pf"][k] for r in res]) for k in FAM}
    q = {k: bh(pf[k]) for k in "ARMC"}
    sig = {k: q[k] < ALPHA for k in "ARMC"}
    gen = np.array([genero(sig["A"][i], sig["R"][i], sig["M"][i], sig["C"][i]) for i in range(m)])
    for i, r in enumerate(res):
        r["q"] = {k: float(q[k][i]) for k in "ARMC"}; r["genero"] = str(gen[i])
        r["color_pos"] = bool(sig["C"][i]); r["num_neg_estricto"] = bool(pf["N"][i] >= P_NEG)
    procs = np.array([r["proc"] for r in res]); nn = np.array([r["n"] for r in res]); nk = np.array([r["n_known"] for r in res])
    # --- conteos y tabla cruzada
    conteo = {g: int((gen == g).sum()) for g in GENEROS}
    conteo_color = {g: int(((gen == g) & sig["C"]).sum()) for g in GENEROS}
    sitios = [s for s in dict.fromkeys(procs.tolist()) if (procs == s).sum() >= 8]
    sitios.sort(key=lambda s: -(procs == s).sum())
    cruz = {s: {g: int(((procs == s) & (gen == g)).sum()) for g in GENEROS} for s in sitios}
    for s in sitios:
        cruz[s]["fichas"] = int((procs == s).sum()); cruz[s]["color_pos"] = int(((procs == s) & sig["C"]).sum())
    mk = np.isin(procs, [s for s in sitios if s != "sin procedencia"])
    chi_sitio = chi2_perm(gen[mk], procs[mk], rng) if mk.sum() else None
    # --- pregunta clave
    Cp = sig["C"]; Nn = pf["N"] >= P_NEG; Np = pf["N"] < ALPHA
    K = int((Cp & Nn).sum())
    terc = np.digitize(nn, np.quantile(nn, [1 / 3, 2 / 3]))
    R = 9999
    sim_u = np.array([(rng.permutation(Cp) & Nn).sum() for _ in range(R)])
    sim_s = np.zeros(R, int)
    for t in np.unique(terc):
        ix = np.where(terc == t)[0]
        sim_s += np.array([(rng.permutation(Cp[ix]) & Nn[ix]).sum() for _ in range(R)])

    def tails(sim):
        lo = (np.sum(sim <= K) + 1) / (R + 1); hi = (np.sum(sim >= K) + 1) / (R + 1)
        return {"esperado": float(sim.mean()), "ic95": [float(np.quantile(sim, .025)), float(np.quantile(sim, .975))],
                "p_menos": float(lo), "p_mas": float(hi), "p_bilateral": float(min(1, 2 * min(lo, hi)))}
    pi0 = lambda p: float(min(1.0, (p > 0.5).mean() / 0.5)) if len(p) else None  # noqa: E731
    cand = sorted([r for r in res if r["color_pos"] and r["num_neg_estricto"]], key=lambda r: r["pf"]["C"])
    clave = {"color_pos": int(Cp.sum()), "num_neg_estricto": int(Nn.sum()), "num_pos_p05": int(Np.sum()),
             "color_sin_numero_estricto": K, "frac_de_color_pos": float(K / max(Cp.sum(), 1)),
             "indep_sin_estratos": tails(sim_u), "indep_estratificada_n": tails(sim_s),
             "tabla_2x2_Cpos_x_Npos05": [[int((Cp & Np).sum()), int((Cp & ~Np).sum())], [int((~Cp & Np).sum()), int((~Cp & ~Np).sum())]],
             "pi0_N_todas": pi0(pf["N"]), "pi0_N_color_pos": pi0(pf["N"][Cp]), "pi0_N_color_neg": pi0(pf["N"][~Cp]),
             "pi0_C_todas": pi0(pf["C"]),
             "genero_C_tabla_color": conteo[GENEROS[3]],
             "estricto_n_known>=30": int((Cp & Nn & (nk >= 30)).sum()),
             "candidatos": [{"qu": r["qu"], "kh": r["kh"], "proc": r["proc"], "n": r["n"], "n_known": r["n_known"],
                             "pC": r["pf"]["C"], "qC": r["q"]["C"], "pN": r["pf"]["N"],
                             "rasgos_color_p<0.05": [f for f in COLF if r["p"][f] < 0.05], "DEC": r["DEC"]} for r in cand],
             "candidatos_por_sitio": {}}
    for r in cand:
        clave["candidatos_por_sitio"][r["proc"]] = clave["candidatos_por_sitio"].get(r["proc"], 0) + 1
    # --- clustering
    Z = np.clip(np.array([[r["z"][f] for f in ZFEATS] for r in res]), -3, 8)
    gi = np.unique(gen, return_inverse=True)[1]
    ward = fcluster(linkage(Z, "ward"), 5, "maxclust")
    km = KMeans(5, n_init=20, random_state=SEED).fit_predict(Z)
    ari_null = np.array([ari(rng.permutation(gi), ward) for _ in range(999)])
    sil = {}
    for k in range(2, 9):
        lab = fcluster(linkage(Z, "ward"), k, "maxclust"); sil[k] = float(silhouette_score(Z, lab))
    tab_ward = {g: [int(((gen == g) & (ward == k)).sum()) for k in range(1, 6)] for g in GENEROS}
    centros = {int(k): {f: round(float(Z[ward == k][:, j].mean()), 2) for j, f in enumerate(ZFEATS)} for k in range(1, 6)}
    clus = {"ari_ward": ari(gi, ward), "ari_kmeans": ari(gi, km), "ari_ward_vs_kmeans": ari(ward, km),
            "ari_azar_p": float(((ari_null >= ari(gi, ward)).sum() + 1) / 1000),
            "silueta_ward_k": sil, "silueta_reglas": float(silhouette_score(Z, gi)) if len(set(gi)) > 1 else None,
            "tabla_genero_x_ward": tab_ward, "centros_ward_z": centros, "tam_ward": [int((ward == k).sum()) for k in range(1, 6)]}
    # --- validacion externa (descriptores de digitos, no usados en reglas)
    ext = {}
    for d in ["DEC", "zDEC", "D1"]:
        ok = np.array([r[d] is not None for r in res])
        x = np.array([r[d] for r in res if r[d] is not None], float)
        ext[d] = {"p_kruskal_perm": float(kruskal_perm(x, gen[ok], rng)), "n": int(ok.sum()),
                  "mediana_por_genero": {g: (float(np.median(x[gen[ok] == g])) if (gen[ok] == g).any() else None) for g in GENEROS}}
    # --- anclas
    inca = procs == "Incahuasi"
    a, b_ = int((inca & (gen == GENEROS[0])).sum()), int(inca.sum())
    c_, d_ = int((~inca & (gen == GENEROS[0])).sum()), int((~inca).sum())
    from scipy.stats import fisher_exact
    anclas = {"modelo": {k: modelo[k] for k in ("obs", "azar", "z", "p", "pf", "genero", "DEC", "zDEC")},
              "incahuasi": {"fichas": b_, "generos": {g: int((inca & (gen == g)).sum()) for g in GENEROS},
                            "frac_A": a / b_ if b_ else None, "resto_frac_A": c_ / d_,
                            "fisher_p": float(fisher_exact([[a, b_ - a], [c_, d_ - c_]], alternative="greater")[1]),
                            "pA<0.05_sin_BH": int((inca & (pf["A"] < 0.05)).sum()),
                            "color_pos": int((inca & Cp).sum()), "R_pos": int((inca & sig["R"]).sum()),
                            "codigos_A": sorted({r["qu"] for r in res if r["proc"] == "Incahuasi" and r["genero"] == GENEROS[0]})}}
    anclas["modelo_ward_mas_cercano"] = int(1 + np.argmin([np.linalg.norm(np.clip([modelo["z"][f] for f in ZFEATS], -3, 8) - Z[ward == k].mean(0)) for k in range(1, 6)]))
    anclas["incahuasi_ward"] = [int((inca & (ward == k)).sum()) for k in range(1, 6)]
    out = {"B": B, "seed": SEED, "fichas_total": len(todas), "evaluables": m, "excluidas": motivos_excl,
           "positivas_bh": {k: int(sig[k].sum()) for k in "ARMC"}, "p<0.05_sin_bh": {k: int((pf[k] < 0.05).sum()) for k in FAM},
           "H_con_orden_interno_pR2<0.05": int(((gen == GENEROS[1]) & (pf["R2"] < 0.05)).sum()),
           "conteo_generos": conteo, "de_ellas_con_color_pos": conteo_color, "cruzada_sitio": cruz,
           "chi2_genero_x_sitio": chi_sitio, "clave": clave, "clustering": clus, "externa": ext, "anclas": anclas,
           "segundos": round(time.time() - t0, 1), "fichas": res}
    pathlib.Path(out_path).parent.mkdir(parents=True, exist_ok=True)
    json.dump(out, open(out_path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(json.dumps({k: v for k, v in out.items() if k != "fichas"}, ensure_ascii=False, indent=1))


def run_posterior(json_path, out_path, rng):
    """POSTERIOR (despues de ver el corpus; no forma parte del pre-registro). Solo relee el JSON por ficha."""
    from scipy.cluster.hierarchy import linkage, fcluster
    from scipy.stats import fisher_exact, spearmanr
    d = json.load(open(json_path, encoding="utf-8")); res = d["fichas"]; m = len(res)
    gen = np.array([r["genero"] for r in res]); procs = np.array([r["proc"] for r in res])
    nk = np.array([r["n_known"] for r in res]); inca = procs == "Incahuasi"
    Z = np.clip(np.array([[r["z"][f] for f in ZFEATS] for r in res]), -3, 8)
    ward = fcluster(linkage(Z, "ward"), 5, "maxclust")
    out = {}
    # P1: aritmetica con nulo N1 (Bonferroni de F1 y GTOT), y con N2 sin BH
    pA1 = np.minimum(1, 2 * np.minimum([r["p"]["F1"] for r in res], [r["p"]["GTOT"] for r in res]))
    qA1 = bh(pA1); pA2 = np.array([r["pf"]["A"] for r in res])

    def two(mask):
        a, b = int((inca & mask).sum()), int(inca.sum()); c, e = int((~inca & mask).sum()), int((~inca).sum())
        return {"incahuasi": [a, b], "resto": [c, e], "fisher_p": float(fisher_exact([[a, b - a], [c, e - c]], alternative="greater")[1])}
    out["P1_aritmetica_N1"] = {"p<0.05": two(pA1 < 0.05), "q<0.05": two(qA1 < 0.05), "esperadas_p05": 0.05 * m,
                               "N2_p<0.05": two(pA2 < 0.05),
                               "codigos_q<0.05": sorted({(r["qu"], r["proc"]) for r, q in zip(res, qA1) if q < 0.05})}
    # P2: cluster de Ward por sitio y por genero, tamano
    out["P2_ward"] = {}
    for k in range(1, 6):
        mk = ward == k
        sit = {}
        for s_ in procs[mk]:
            sit[s_] = sit.get(s_, 0) + 1
        out["P2_ward"][k] = {"fichas": int(mk.sum()), "mediana_n_known": float(np.median(nk[mk])),
                             "incahuasi": two(mk), "sitios": dict(sorted(sit.items(), key=lambda kv: -kv[1])[:6]),
                             "color_sin_numero": int(sum(r["color_pos"] and r["num_neg_estricto"] for r, x in zip(res, mk) if x)),
                             "codigos": sorted({r["qu"] for r, x in zip(res, mk) if x}) if mk.sum() <= 20 else None}
    # P3: tamano como confusor
    out["P3_tamano"] = {"mediana_n_known_por_genero": {g: float(np.median(nk[gen == g])) for g in GENEROS if (gen == g).any()},
                        "kruskal_p": float(kruskal_perm(nk.astype(float), gen, rng)),
                        "spearman_n_vs_-log_pN": float(spearmanr(nk, -np.log10([r["pf"]["N"] for r in res]))[0]),
                        "spearman_n_vs_-log_pC": float(spearmanr(nk, -np.log10([r["pf"]["C"] for r in res]))[0])}
    # P4: color sin numero por formato de color y por tamano
    cand = [r for r in res if r["color_pos"] and r["num_neg_estricto"]]
    fmt = {"solo_SERI": 0, "bandas_o_grupo": 0, "ambos": 0, "ninguno_p05": 0}
    for r in cand:
        s_ = r["p"]["SERI"] < 0.05; b_ = any(r["p"][f] < 0.05 for f in ("COL", "CGRP", "BAND"))
        fmt["ambos" if s_ and b_ else "solo_SERI" if s_ else "bandas_o_grupo" if b_ else "ninguno_p05"] += 1
    out["P4_candidatos"] = {"formato": fmt, "n_known>=30": sum(r["n_known"] >= 30 for r in cand),
                            "n_known>=30_y_pN>=0.5": sorted({r["qu"] for r in cand if r["n_known"] >= 30 and r["pf"]["N"] >= 0.5}),
                            "frac_evaluables": len(cand) / m, "frac_total": len(cand) / d["fichas_total"],
                            "quipus_distintos": len({r["qu"] for r in cand})}
    # P5: potencia. Entre las de color positivo, fraccion numerica negativa por tercil de tamano
    Cp = np.array([r["color_pos"] for r in res]); Nn = np.array([r["num_neg_estricto"] for r in res])
    terc = np.digitize(nk, np.quantile(nk, [1 / 3, 2 / 3]))
    out["P5_por_tercil_n_known"] = {int(t): {"fichas": int((terc == t).sum()), "color_pos": int((Cp & (terc == t)).sum()),
                                             "num_neg": int((Nn & (terc == t)).sum()), "K": int((Cp & Nn & (terc == t)).sum()),
                                             "rango": [int(nk[terc == t].min()), int(nk[terc == t].max())]} for t in np.unique(terc)}
    json.dump(out, open(out_path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(json.dumps(out, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("modo", choices=["modelo", "sintetico", "corpus", "posterior"])
    ap.add_argument("args", nargs="*")
    a = ap.parse_args()
    rng = np.random.default_rng(SEED)
    if a.modo == "modelo":
        show(run_model(a.args[0], rng), "MODELO")
    elif a.modo == "sintetico":
        run_synth(rng)
    elif a.modo == "posterior":
        run_posterior(a.args[0], a.args[1], rng)
    else:
        run_corpus(a.args[0], a.args[1], a.args[2], rng)
