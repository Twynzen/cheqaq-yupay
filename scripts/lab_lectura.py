"""Linea LECTURA (lab): orden de motivos, totales ocultos y alineamiento local con el modelo de Huanuco.
Reglas en lab/lectura_prereg.md. La salida JSON es privada (reports/private/lab/).
uso:
  python -I scripts/lab_lectura.py modelo MODELO.csv                 (controles sin corpus)
  python -I scripts/lab_lectura.py r1|r2|r3 DB MODELO.csv OUT.json   (reglas 1, 2, 3; r3 acepta --parte i/k)
  python -I scripts/lab_lectura.py r3fin OUT.json                    (une partes de r3: BH, agregado y senuelos)
  python -I scripts/lab_lectura.py fichas DB MODELO.csv OUT.json DIR (tablas de lectura privadas)
"""
import argparse, csv, json, pathlib, sqlite3, sys, time
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))
import numpy as np  # noqa: E402

SEED = 20261130
B = 999
NAMES = ["AABB", "ABAB", "CAB"]
MODEL_GROUPS = [(1, 2), (3, 6), (7, 12), (13, 21), (22, 24), (25, 25), (26, 26)]
SIGNIF = {1: "albaniles", 2: "agricultores", 3: "yanaconas de Huayna Capac", 4: "yanaconas de Tupac Inca Yupanqui",
          5: "mitmas a Chachapoyas", 6: "mitmas a Quito", 7: "mineros de oro", 8: "mineros de plata",
          9: "recolectores de plumas", 10: "recolectores de miel", 11: "tejedores", 12: "tintoreros",
          13: "guardas de ganado", 14: "guardas de maiz", 15: "guardas de aji", 16: "guardas de sal",
          17: "guardas de coca", 18: "cazadores de venados", 19: "zapateros", 20: "carpinteros", 21: "alfareros",
          22: "servicios de tambo y otros", 23: "servicios de tambo y otros", 24: "servicios de tambo y otros",
          25: "soldados y hamaqueros", 26: "agricultores y otros servicios locales"}


# ---------- utilidades ----------
def rng_for(rule, i):
    return np.random.default_rng([SEED, rule, i])


def pval(x):
    return float(((x[1:] >= x[0]).sum() + 1) / len(x))


def bh(ps):
    ps = np.asarray(ps, float); m = len(ps); q = np.empty(m); prev = 1.0
    order = np.argsort(ps)
    for rank in range(m, 0, -1):
        i = order[rank - 1]; prev = min(prev, ps[i] * m / rank); q[i] = prev
    return q


def color_codes(color):
    codes = {c: i + 1 for i, c in enumerate(sorted(set(color) - {""}))}
    return np.array([codes.get(x, 0) for x in color])


def blocks_of(grupo):
    """Bloques: tramos maximos de cuerdas seguidas con el mismo grupo resuelto. contig[i]: bloque i pegado al i+1."""
    g = list(grupo); out = []; i = 0; n = len(g)
    while i < n:
        j = i
        while j < n and g[j] == g[i]:
            j += 1
        if g[i] != "":
            out.append((i, j))
        i = j
    contig = [out[k][1] == out[k + 1][0] for k in range(len(out) - 1)]
    return out, contig


def windows(grupo):
    g = np.asarray(grupo)
    if len(g) < 4:
        return np.zeros(0, int)
    ok = (g[:-3] != "") & (g[:-3] == g[1:-2]) & (g[:-3] == g[2:-1]) & (g[:-3] == g[3:])
    return np.where(ok)[0]


def motif_masks(v, w):
    """v: (n,) valores reales. Devuelve (3, len(w)) booleano: AABB, ABAB, CAB por ventana."""
    if len(w) == 0:
        return np.zeros((3, 0), bool)
    v1, v2, v3, v4 = v[w], v[w + 1], v[w + 2], v[w + 3]
    with np.errstate(invalid="ignore"):
        ok = (v1 > 0) & (v2 > 0) & (v3 > 0) & (v4 > 0)
        return np.stack([ok & (v1 == v2) & (v3 == v4) & (v1 != v3),
                         ok & (v1 == v3) & (v2 == v4) & (v1 != v2),
                         ok & (v1 > v2) & (v2 == v3) & (v3 == v4)])


def evaluable(f):
    return f.n_known >= 10 and len(set(f.grupo.tolist()) - {""}) >= 2


def shuffled(valor, c, rng):
    perm = np.argsort(rng.random((B, len(valor))), axis=1)
    return np.vstack([valor[None, :], valor[perm]]), np.vstack([c[None, :], c[perm]])


# ---------- modelo ----------
class Model:
    def __init__(self, v, col, groups=None):
        self.v = np.asarray(v, float); self.col = list(col)
        self.c = color_codes(np.array(self.col))
        self.groups = groups or [(lo - 1, hi) for lo, hi in MODEL_GROUPS]
        self.sizes = np.array([e - s for s, e in self.groups])
        self.sign = np.sign(self.v[:, None] - self.v[None, :]).astype(np.int8)
        self.same = (self.c[:, None] == self.c[None, :])
        self.wins = [(i, j) for i in range(len(self.groups)) for j in range(i + 1, len(self.groups))
                     if self.sizes[i:j + 1].sum() >= 6]

    def decoy(self, rng):
        idx = np.concatenate([s + rng.permutation(e - s) for s, e in self.groups])
        return Model(self.v[idx], [self.col[i] for i in idx], self.groups)


def load_model(path):
    rows = [r for r in csv.DictReader(open(path, encoding="utf-8-sig")) if "." not in r["cuerda"]]
    return Model([float(r["valor"]) for r in rows], [r["color_ascher"] for r in rows])


def model_as_ficha(M):
    grupo = np.array([str(k) for k, (s, e) in enumerate(M.groups) for _ in range(e - s)])
    return M.v.copy(), np.array(M.col), grupo


# ---------- regla 1 ----------
ORDERS = [(0, 1, 2), (0, 2, 1), (1, 0, 2), (1, 2, 0), (2, 0, 1), (2, 1, 0)]


def type_positions(valor, grupo):
    w = windows(grupo); mm = motif_masks(valor, w)
    return {t: float(w[mm[t]].mean()) for t in range(3) if mm[t].any()}, mm.sum(1).tolist()


def order_score(pos_list, order):
    """Suma sobre fichas y parejas de tipos: +1 si estan en el orden dado, -1 si al reves."""
    rank = {t: k for k, t in enumerate(order)}; s = 0
    for pos in pos_list:
        ts = sorted(pos, key=lambda t: rank[t])
        for a_ in range(len(ts)):
            for b_ in range(a_ + 1, len(ts)):
                s += int(np.sign(pos[ts[b_]] - pos[ts[a_]]))
    return s


def rule1(pos_list, rng):
    obs = [order_score(pos_list, o) for o in ORDERS]
    null = np.zeros((B, 6))
    for b in range(B):
        sh = []
        for pos in pos_list:
            ts = list(pos); vals = [pos[t] for t in ts]; pr = rng.permutation(len(ts))
            sh.append({ts[k]: vals[pr[k]] for k in range(len(ts))})
        null[b] = [order_score(sh, o) for o in ORDERS]
    allm = np.vstack([np.array(obs)[None, :], null])
    pairs = {}
    for a_ in range(3):
        for b_ in range(a_ + 1, 3):
            d = [np.sign(p[b_] - p[a_]) for p in pos_list if a_ in p and b_ in p]
            pairs[f"{NAMES[a_]}<{NAMES[b_]}"] = {"antes": int(sum(x > 0 for x in d)), "despues": int(sum(x < 0 for x in d))}
    return {"fichas": len(pos_list), "O_modelo": obs[0], "azar_media": float(null[:, 0].mean()),
            "azar_sd": float(null[:, 0].std()), "p_modelo": pval(allm[:, 0]),
            "O_por_orden": {"<".join(NAMES[t] for t in o): obs[k] for k, o in enumerate(ORDERS)},
            "O_max": int(max(obs)), "azar_max_media": float(null.max(1).mean()), "p_max": pval(allm.max(1)),
            "parejas": pairs}


# ---------- regla 2 ----------
def rule2_layout(valor, grupo):
    blocks, contig = blocks_of(grupo)
    w = windows(grupo); mm = motif_masks(valor, w).any(0); starts = w[mm]
    bstart = np.array([s for s, _ in blocks])
    mot = np.zeros(len(blocks), bool)
    if len(starts):
        mot[np.searchsorted(bstart, starts, side="right") - 1] = True
    runs = []  # (b0, L, s, e, con_motivo)
    for b0 in range(len(blocks)):
        for L in (1, 2, 3):
            if b0 + L > len(blocks) or (L > 1 and not contig[b0 + L - 2]):
                break
            runs.append((b0, L, blocks[b0][0], blocks[b0 + L - 1][1], bool(mot[b0:b0 + L].any())))
    return blocks, runs, int(mm.sum())


def rule2_stats(V, blocks, runs, delta=0.0):
    """V: (r, n). Devuelve dict de matrices (r, nruns) booleanas: a100, a10, b, c."""
    r, n = V.shape
    nan = np.isnan(V)
    cs = np.concatenate([np.zeros((r, 1)), np.cumsum(np.where(nan, 0.0, V), 1)], 1)
    cn = np.concatenate([np.zeros((r, 1), int), np.cumsum(nan, 1)], 1)
    s = np.array([x[2] for x in runs]); e = np.array([x[3] for x in runs]); L = np.array([x[1] for x in runs])
    tot = cs[:, e] - cs[:, s]
    valid = ((cn[:, e] - cn[:, s]) == 0) & (tot > 0)
    tot = tot + delta  # delta != 0 solo en el control posterior de casi-aciertos
    a100 = valid & (np.mod(tot, 100) == 0); a10 = valid & (np.mod(tot, 10) == 0)
    big = 1e9; off = np.arange(r)[:, None] * big
    # b: total igual a una cuerda fuera del tramo
    Vs = np.sort(np.where(nan, -1.0, V), 1) + off
    q = (np.where(valid, tot, -5.0) + off).ravel()
    cnt = (np.searchsorted(Vs.ravel(), q, "right") - np.searchsorted(Vs.ravel(), q, "left")).reshape(r, -1)
    hb = cnt > 0
    for k in np.where(hb.any(0))[0]:
        rows = np.where(hb[:, k])[0]
        inside = (V[rows, s[k]:e[k]] == tot[rows, k][:, None]).sum(1)
        hb[rows, k] = cnt[rows, k] > inside
    # c: total de tramo de 2-3 bloques igual al total valido de otro bloque fuera del tramo
    bs = np.array([x[0] for x in blocks]); be = np.array([x[1] for x in blocks])
    bt = cs[:, be] - cs[:, bs]; bv = ((cn[:, be] - cn[:, bs]) == 0) & (bt > 0)
    btv = np.where(bv, bt, -1.0)
    Bs = np.sort(btv, 1) + off
    cnt = (np.searchsorted(Bs.ravel(), q, "right") - np.searchsorted(Bs.ravel(), q, "left")).reshape(r, -1)
    hc = (cnt > 0) & (L[None, :] >= 2)
    b0 = np.array([x[0] for x in runs])
    for k in np.where(hc.any(0))[0]:
        rows = np.where(hc[:, k])[0]
        inside = (btv[rows, b0[k]:b0[k] + L[k]] == tot[rows, k][:, None]).sum(1)
        hc[rows, k] = cnt[rows, k] > inside
    return {"a100": a100, "a10": a10, "b": hb, "c": hc}


def rule2_ficha(valor, grupo, rng):
    blocks, runs, nmot = rule2_layout(valor, grupo)
    if nmot == 0 or not runs:
        return None
    V, _ = shuffled(valor, np.zeros(len(valor), int), rng)
    mot = np.array([x[4] for x in runs])
    out = {k: np.zeros((2, B + 1)) for k in ("a100", "a10", "b", "c")}
    step = max(1, int(4e6 // max(1, len(runs) + len(valor))))
    for lo in range(0, B + 1, step):
        st = rule2_stats(V[lo:lo + step], blocks, runs)
        for k in out:
            out[k][0, lo:lo + step] = st[k][:, mot].sum(1)
            out[k][1, lo:lo + step] = st[k][:, ~mot].sum(1)
    return out, int(mot.sum()), int((~mot).sum())


# ---------- regla 3 ----------
def alignments(blocks, contig, M):
    """Lista de alineamientos posibles: (idx ficha, idx modelo, cobertura, sentido, b0, gi, gj)."""
    out = []; nb = len(blocks)
    if nb < 2:
        return out
    for orient in (0, 1):
        bl = blocks if orient == 0 else blocks[::-1]
        ct = contig if orient == 0 else contig[::-1]
        sz = np.array([e - s for s, e in bl])
        run = np.ones(nb, int)  # bloques contiguos seguidos a partir de b
        for b in range(nb - 2, -1, -1):
            run[b] = run[b + 1] + 1 if ct[b] else 1
        for gi, gj in M.wins:
            L = gj - gi + 1
            if nb < L:
                continue
            ok = run[:nb - L + 1] >= L
            for k in range(L):
                a_ = sz[k:nb - L + 1 + k]; m_ = M.sizes[gi + k]
                ok &= (np.minimum(a_, m_) / np.maximum(a_, m_)) >= 0.5
            for b0 in np.where(ok)[0]:
                idx, midx, num, den = [], [], 0, 0
                for k in range(L):
                    s, e = bl[b0 + k]; ms, me = M.groups[gi + k]; m = min(e - s, me - ms)
                    idx += list(range(s, s + m)) if orient == 0 else list(range(e - 1, e - 1 - m, -1))
                    midx += list(range(ms, ms + m)); num += m; den += max(e - s, me - ms)
                if num >= 6:
                    out.append((np.array(idx), np.array(midx), num / den, orient, int(b0), gi, gj))
    return out


_TRI = {}


def tri(m):
    if m not in _TRI:
        _TRI[m] = np.triu_indices(m, 1)
    return _TRI[m]


def score(Vp, C, al, M, parts=False):
    """Vp: (r, n) con NaN donde el valor es desconocido o <= 0. Devuelve S (r,)."""
    idx, midx, cov = al[0], al[1], al[2]
    iu, ju = tri(len(idx))
    Vs = Vp[:, idx]; Cs = C[:, idx]
    with np.errstate(invalid="ignore"):
        av = (np.sign(Vs[:, iu] - Vs[:, ju]) == M.sign[midx[iu], midx[ju]][None, :]).sum(1)
    ci, cj = Cs[:, iu], Cs[:, ju]
    ac = ((ci > 0) & (cj > 0) & ((ci == cj) == M.same[midx[iu], midx[ju]][None, :])).sum(1)
    P = 2 * len(iu)
    S = cov * (2.0 * (av + ac) - P) / np.sqrt(P)
    return (S, av, ac, len(iu)) if parts else S


def best(Vp, C, als, M):
    T = np.full(len(Vp), -np.inf); arg = -1; top = -np.inf
    for k, al in enumerate(als):
        S = score(Vp, C, al, M)
        if S[0] > top:
            top, arg = S[0], k
        np.maximum(T, S, out=T)
    return T, arg


def positive(V):
    with np.errstate(invalid="ignore"):
        return np.where(V > 0, V, np.nan)


def rule3_ficha(valor, color, grupo, M, decoys, rng):
    blocks, contig = blocks_of(grupo)
    als = alignments(blocks, contig, M)
    if not als:
        return None
    c = color_codes(color)
    V, C = shuffled(valor, c, rng); Vp = positive(V)
    T, arg = best(Vp, C, als, M)
    al = als[arg]; S, av, ac, npairs = score(Vp, C, al, M, parts=True)
    td = [float(best(Vp[:1], C[:1], als, D)[0][0]) for D in decoys]
    return {"T": float(T[0]), "azar": float(T[1:].mean()), "p": pval(T), "n_alineamientos": len(als),
            "T_senuelos": td,
            "mejor": {"sentido": "directo" if al[3] == 0 else "inverso", "bloque_inicial": al[4],
                      "grupos_modelo": [al[5] + 1, al[6] + 1], "idx": al[0].tolist(),
                      "cuerdas_modelo": (al[1] + 1).tolist(), "cobertura": float(al[2]),
                      "acuerdo_valor": int(av[0]), "acuerdo_color": int(ac[0]), "parejas": int(npairs),
                      "p_valor_fijo": pval(av.astype(float)), "p_color_fijo": pval(ac.astype(float)),
                      "p_fijo": pval(S)}}, T


# ---------- sinteticos y controles ----------
def synth_random(rng, nblocks=12):
    sizes = rng.integers(1, 10, nblocks)
    grupo = np.concatenate([[f"g{k}"] * s for k, s in enumerate(sizes)])
    n = len(grupo)
    return rng.integers(1, 60, n).astype(float), rng.choice(np.array(["x", "y", "z"]), n), grupo


def synth_embed(M, rng):
    v0, c0, g0 = synth_random(rng, 5); v1, c1, g1 = synth_random(rng, 5)
    ren = {c: f"t{k}" for k, c in enumerate(sorted(set(M.col)))}
    mv, mc, mg = model_as_ficha(M)
    return (np.concatenate([v0, mv * 3, v1]), np.concatenate([c0, [ren[x] for x in mc], c1]),
            np.concatenate([[f"a{x}" for x in g0], [f"m{x}" for x in mg], [f"b{x}" for x in g1]]))


def cmd_modelo(a):
    M = load_model(a.modelo); rng = np.random.default_rng(SEED)
    decoys = [M.decoy(rng) for _ in range(99)]
    mv, mc, mg = model_as_ficha(M)
    pos, cnt = type_positions(mv, mg)
    print("R1 modelo: ventanas", cnt, "posiciones", pos)
    r2 = rule2_ficha(mv, mg, rng_for(2, 10**6))
    for k in ("a100", "a10", "b", "c"):
        x = r2[0][k]
        print(f"R2 modelo {k}: con motivo {x[0, 0]:.0f} azar {x[0, 1:].mean():.2f} p {pval(x[0])} | control {x[1, 0]:.0f} azar {x[1, 1:].mean():.2f}")
    r3, _ = rule3_ficha(mv, mc, mg, M, decoys, rng_for(3, 10**6))
    print("R3 modelo contra si mismo: T", round(r3["T"], 2), "azar", round(r3["azar"], 2), "p", r3["p"],
          "rango entre senuelos", 1 + sum(t >= r3["T"] for t in r3["T_senuelos"]), r3["mejor"]["grupos_modelo"])
    v, c, g = synth_embed(M, rng)
    r3, _ = rule3_ficha(v, c, g, M, decoys, rng_for(3, 10**6 + 1))
    print("R3 sintetico con modelo x3: T", round(r3["T"], 2), "azar", round(r3["azar"], 2), "p", r3["p"],
          "rango entre senuelos", 1 + sum(t >= r3["T"] for t in r3["T_senuelos"]), r3["mejor"]["grupos_modelo"],
          r3["mejor"]["sentido"], "n_al", r3["n_alineamientos"])
    t0 = time.time(); ps, p2 = [], []
    for k in range(40):
        v, c, g = synth_random(rng, 20)
        r = rule3_ficha(v, c, g, M, decoys[:5], rng_for(3, 2 * 10**6 + k))
        if r:
            ps.append(r[0]["p"])
        r = rule2_ficha(v, g, rng_for(2, 2 * 10**6 + k))
        if r:
            p2.append(pval(r[0]["a10"][0] + r[0]["b"][0] + r[0]["c"][0]))
    print("R3 sinteticos sin estructura: n", len(ps), "p<0.05:", sum(p < 0.05 for p in ps), "mediana", float(np.median(ps)),
          "seg", round(time.time() - t0, 1))
    print("R2 sinteticos sin estructura con algun motivo: n", len(p2), "p<0.05:", sum(p < 0.05 for p in p2))


# ---------- corpus ----------
def corpus(db):
    from quipu.data import load_fichas
    c = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
    proc = dict(c.execute("select codigo_qu, procedencia from quipus"))
    return [(i, f) for i, f in enumerate(load_fichas(db)) if evaluable(f)], proc


def merge_out(path, key, val):
    p = pathlib.Path(path); p.parent.mkdir(parents=True, exist_ok=True)
    d = json.load(open(p, encoding="utf-8")) if p.exists() else {}
    d[key] = val
    json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def cmd_r1(a):
    F, proc = corpus(a.db); pos_list, who = [], []
    for i, f in F:
        pos, cnt = type_positions(f.valor, f.grupo)
        if len(pos) >= 2:
            pos_list.append(pos); who.append({"qu": f.qu, "kh": f.kh, "ventanas": cnt,
                                              "orden": [NAMES[t] for t in sorted(pos, key=pos.get)]})
    r = rule1(pos_list, np.random.default_rng([SEED, 1])); r["por_ficha"] = who
    r["tres_tipos"] = int(sum(len(p) == 3 for p in pos_list))
    tri_ = {}
    for w in who:
        if len(w["orden"]) == 3:
            k = "<".join(w["orden"]); tri_[k] = tri_.get(k, 0) + 1
    r["ordenes_en_fichas_con_tres"] = tri_
    merge_out(a.out, "regla1", r)
    print(json.dumps({k: v for k, v in r.items() if k != "por_ficha"}, ensure_ascii=False))


def cmd_r2(a):
    F, proc = corpus(a.db); t0 = time.time()
    keys = ("a100", "a10", "b", "c"); AGG = {k: np.zeros((2, B + 1)) for k in keys}; res = []; nr = [0, 0]
    for i, f in F:
        r = rule2_ficha(f.valor, f.grupo, rng_for(2, i))
        if r is None:
            continue
        out, nm, nc = r; nr[0] += nm; nr[1] += nc
        Z = np.zeros(B + 1)
        for k in keys:
            AGG[k] += out[k]
            if k != "a10":
                x = out[k][0]; sd = x[1:].std()
                Z += (x - x[1:].mean()) / sd if sd > 0 else 0.0
        res.append({"qu": f.qu, "kh": f.kh, "proc": proc.get(f.qu) or "sin procedencia", "tramos": nm,
                    "obs": {k: float(out[k][0, 0]) for k in keys}, "azar": {k: float(out[k][0, 1:].mean()) for k in keys},
                    "Z": float(Z[0]), "p": pval(Z)})
    q = bh([r["p"] for r in res])
    for r, qi in zip(res, q):
        r["q"] = float(qi)
    agg = {k: {"con_motivo": {"real": float(AGG[k][0, 0]), "azar": float(AGG[k][0, 1:].mean()), "p": pval(AGG[k][0])},
               "control": {"real": float(AGG[k][1, 0]), "azar": float(AGG[k][1, 1:].mean()), "p": pval(AGG[k][1])}} for k in keys}
    for k in keys:  # diferencia de log-razones: con motivo frente a control (descriptivo)
        m_, c_ = AGG[k][0], AGG[k][1]
        agg[k]["razon_con_motivo"] = float(m_[0] / m_[1:].mean()) if m_[1:].mean() > 0 else None
        agg[k]["razon_control"] = float(c_[0] / c_[1:].mean()) if c_[1:].mean() > 0 else None
    out = {"fichas": len(res), "tramos_con_motivo": nr[0], "tramos_control": nr[1], "agregado": agg,
           "sig_bh": int((q < 0.05).sum()), "p_menor_005": int(sum(r["p"] < 0.05 for r in res)),
           "por_ficha": sorted(res, key=lambda r: (r["p"], -r["Z"])), "segundos": round(time.time() - t0, 1)}
    merge_out(a.out, "regla2", out)
    print(json.dumps({k: v for k, v in out.items() if k != "por_ficha"}, ensure_ascii=False))
    for r in out["por_ficha"][:12]:
        print(r["qu"], r["kh"], r["tramos"], r["obs"], {k: round(v, 2) for k, v in r["azar"].items()}, r["p"], round(r["q"], 3))


def cmd_post2(a):
    """POSTERIOR: casi-aciertos. Compara los aciertos exactos de la regla 2 (datos reales, sin barajar)
    con los que salen al desplazar el total del tramo en +-1, +-2, +-3 (b, c) o en 10..90 (a100)."""
    F, proc = corpus(a.db); res = {}
    deltas = [0, -3, -2, -1, 1, 2, 3] + list(range(10, 100, 10))
    acc = {d: np.zeros((2, 3)) for d in deltas}
    for i, f in F:
        blocks, runs, nmot = rule2_layout(f.valor, f.grupo)
        if nmot == 0 or not runs:
            continue
        mot = np.array([x[4] for x in runs])
        for d in deltas:
            st = rule2_stats(f.valor[None, :], blocks, runs, float(d))
            for j, k in enumerate(("a100", "b", "c")):
                acc[d][0, j] += st[k][0, mot].sum(); acc[d][1, j] += st[k][0, ~mot].sum()
    for g, name in enumerate(("con_motivo", "control")):
        res[name] = {"a100": {"exacto": acc[0][g, 0], "media_residuos_10_a_90": float(np.mean([acc[d][g, 0] for d in range(10, 100, 10)]))},
                     "b": {"exacto": acc[0][g, 1], "media_desplazados": float(np.mean([acc[d][g, 1] for d in (-3, -2, -1, 1, 2, 3)])),
                           "desplazados": {str(d): acc[d][g, 1] for d in (-3, -2, -1, 1, 2, 3)}},
                     "c": {"exacto": acc[0][g, 2], "media_desplazados": float(np.mean([acc[d][g, 2] for d in (-3, -2, -1, 1, 2, 3)])),
                           "desplazados": {str(d): acc[d][g, 2] for d in (-3, -2, -1, 1, 2, 3)}}}
    merge_out(a.out, "regla2_posterior_casi_aciertos", res)
    print(json.dumps(res, ensure_ascii=False))


def cmd_r3(a):
    F, proc = corpus(a.db); t0 = time.time(); M = load_model(a.modelo)
    drng = np.random.default_rng([SEED, 33]); decoys = [M.decoy(drng) for _ in range(99)]
    i0, k0 = (int(x) for x in a.parte.split("/"))
    res = []; AGG = np.zeros(B + 1)
    for j, (i, f) in enumerate(F):
        if j % k0 != i0 - 1:
            continue
        r = rule3_ficha(f.valor, f.color, f.grupo, M, decoys, rng_for(3, i))
        if r is None:
            continue
        d, T = r; AGG += T
        d.update(qu=f.qu, kh=f.kh, proc=proc.get(f.qu) or "sin procedencia", n=int(f.n), i=i)
        d["mejor"]["posiciones"] = [int(f.posicion[x]) for x in d["mejor"]["idx"]]
        res.append(d)
    merge_out(a.out, f"regla3_parte_{i0}_de_{k0}", {"por_ficha": res, "AGG": AGG.tolist(), "segundos": round(time.time() - t0, 1)})
    print("parte", a.parte, "fichas", len(res), "seg", round(time.time() - t0, 1))


def cmd_r3fin(a):
    d = json.load(open(a.out, encoding="utf-8"))
    parts = [d[k] for k in sorted(d) if k.startswith("regla3_parte_")]
    res = [r for p in parts for r in p["por_ficha"]]; AGG = np.sum([p["AGG"] for p in parts], 0)
    q = bh([r["p"] for r in res])
    for r, qi in zip(res, q):
        r["q"] = float(qi); r["rango_senuelos"] = 1 + int(sum(t >= r["T"] for t in r["T_senuelos"]))
    sig = [r for r in res if r["q"] < 0.05]
    base = sig if sig else res

    def decoy_p(rows):
        real = sum(r["T"] for r in rows); dec = np.sum([r["T_senuelos"] for r in rows], 0)
        return {"fichas": len(rows), "sumaT_modelo": float(real), "sumaT_senuelos_media": float(dec.mean()),
                "sumaT_senuelos_max": float(dec.max()), "p_senuelo": float(((dec >= real).sum() + 1) / (len(dec) + 1))}
    by = {}
    for r in sig:
        by[r["proc"]] = by.get(r["proc"], 0) + 1
    wins = {}
    for r in sig:
        k = "-".join(map(str, r["mejor"]["grupos_modelo"])); wins[k] = wins.get(k, 0) + 1
    out = {"fichas_elegibles": len(res), "agregado": {"sumaT_real": float(AGG[0]), "sumaT_azar": float(AGG[1:].mean()), "p": pval(AGG)},
           "p_menor_005": int(sum(r["p"] < 0.05 for r in res)), "sig_bh": len(sig),
           "sig_por_procedencia": dict(sorted(by.items(), key=lambda kv: -kv[1])),
           "ventana_modelo_en_sig": dict(sorted(wins.items(), key=lambda kv: -kv[1])),
           "senuelos_registrado": decoy_p(base), "senuelos_todas": decoy_p(res),
           "sig_con_rango_senuelo_1a5": int(sum(r["rango_senuelos"] <= 5 for r in sig)),
           "por_ficha": sorted(res, key=lambda r: (r["q"], -r["T"]))}
    d = {k: v for k, v in d.items() if not k.startswith("regla3")}; d["regla3"] = out
    for p in parts:
        pass
    json.dump(d, open(a.out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(json.dumps({k: v for k, v in out.items() if k != "por_ficha"}, ensure_ascii=False))
    for r in out["por_ficha"][:25]:
        m = r["mejor"]
        print(r["qu"], r["kh"], r["proc"][:18], "n", r["n"], "T", round(r["T"], 2), "azar", round(r["azar"], 2), "p", r["p"], "q", round(r["q"], 3),
              "modelo", m["grupos_modelo"], m["sentido"], "cuerdas", len(m["idx"]), "cov", round(m["cobertura"], 2),
              "pv", m["p_valor_fijo"], "pc", m["p_color_fijo"], "rango", r["rango_senuelos"])


def cmd_post3(a):
    """POSTERIOR. (1) Senuelos simetricos: suma de las k mayores T con el modelo real frente a la suma de las k
    mayores T de cada senuelo (cada modelo elige sus propias fichas). (2) Igualdades: de las parejas de cuerdas
    que son iguales en el modelo dentro del mejor alineamiento, cuantas son iguales en la ficha."""
    from quipu.data import load_fichas
    d = json.load(open(a.out, encoding="utf-8")); M = load_model(a.modelo); R = d["regla3"]["por_ficha"]
    T = np.array([r["T"] for r in R]); D = np.array([r["T_senuelos"] for r in R]); sim = {}
    for k in (8, 20, 50):
        real = np.sort(T)[-k:].sum(); dec = np.sort(D, 0)[-k:].sum(0)
        sim[str(k)] = {"modelo": float(real), "senuelos_media": float(dec.mean()), "senuelos_max": float(dec.max()),
                       "p": float((1 + (dec >= real).sum()) / (len(dec) + 1))}
    F = {(f.qu, f.kh): f for f in load_fichas(a.db)}; eq = []
    for r in [x for x in R if x["q"] < 0.05 or x["qu"] == "QU0333"]:
        f = F[(r["qu"], r["kh"])]; m = r["mejor"]; v = f.valor[m["idx"]]; mm = M.v[np.array(m["cuerdas_modelo"]) - 1]
        iu, ju = np.triu_indices(len(v), 1)
        with np.errstate(invalid="ignore"):
            meq = mm[iu] == mm[ju]; feq = (v[iu] == v[ju]) & (v[iu] > 0)
        eq.append({"qu": r["qu"], "kh": r["kh"], "iguales_modelo": int(meq.sum()), "iguales_en_ambos": int((meq & feq).sum()),
                   "iguales_ficha": int(feq.sum()), "parejas": int(len(iu))})
    out = {"senuelos_simetricos": sim, "igualdades": eq}
    merge_out(a.out, "regla3_posterior", out); print(json.dumps(out, ensure_ascii=False))


def cmd_fichas(a):
    from quipu.data import load_fichas
    d = json.load(open(a.out, encoding="utf-8")); M = load_model(a.modelo)
    r3 = {(r["qu"], r["kh"]): r for r in d["regla3"]["por_ficha"]}
    r2 = {(r["qu"], r["kh"]): r for r in d["regla2"]["por_ficha"]}
    r1 = {(r["qu"], r["kh"]): r for r in d["regla1"]["por_ficha"]}
    want = a.qus.split(",")
    for f in load_fichas(a.db):
        if f.qu not in want or (f.qu, f.kh) not in r3:
            continue
        r = r3[(f.qu, f.kh)]; m = r["mejor"]; L = []
        L.append(f"# Ficha de lectura {f.qu} ({f.kh}) — PRIVADA, contiene valores de cuerda\n")
        L.append(f"Procedencia: {r['proc']}. Cuerdas: {f.n}. Tabla generada por scripts/lab_lectura.py.\n")
        L.append("## Mejor alineamiento con el modelo (regla 3)\n")
        L.append(f"- Grupos del modelo {m['grupos_modelo'][0]} a {m['grupos_modelo'][1]}, sentido {m['sentido']}, cobertura {m['cobertura']:.2f}.")
        L.append(f"- T = {r['T']:.2f}; barajado {r['azar']:.2f}; p = {r['p']}; q = {r['q']:.3f}; alineamientos posibles {r['n_alineamientos']}.")
        L.append(f"- Acuerdo de valor {m['acuerdo_valor']}/{m['parejas']} (p fijo {m['p_valor_fijo']}); acuerdo de color {m['acuerdo_color']}/{m['parejas']} (p fijo {m['p_color_fijo']}).")
        L.append(f"- Rango del modelo real entre 99 senuelos: {r['rango_senuelos']} de 100.\n")
        L.append("| pos. ficha | grupo | valor | color | cuerda modelo | valor modelo | color modelo | significado en el modelo |")
        L.append("|---|---|---|---|---|---|---|---|")
        for x, mc in zip(m["idx"], m["cuerdas_modelo"]):
            v = "?" if not np.isfinite(f.valor[x]) else f"{f.valor[x]:g}"
            L.append(f"| {int(f.posicion[x])} | {f.grupo[x][-6:]} | {v} | {f.color[x] or '?'} | {mc} | {M.v[mc - 1]:g} | {M.col[mc - 1]} | {SIGNIF[mc]} |")
        L.append("\n## Pasajes con motivo (v10) y total del bloque que los contiene\n")
        L.append("| motivo | pos. inicial | valores | colores | total del bloque | cuerdas del bloque |")
        L.append("|---|---|---|---|---|---|")
        w = windows(f.grupo); mm = motif_masks(f.valor, w); blocks, _ = blocks_of(f.grupo)
        for t in range(3):
            for s in w[mm[t]]:
                bs, be = next(b for b in blocks if b[0] <= s < b[1]); tot = f.valor[bs:be].sum()
                L.append(f"| {NAMES[t]} | {int(f.posicion[s])} | {', '.join(f'{x:g}' for x in f.valor[s:s + 4])} | {', '.join(f.color[s:s + 4])} | {'?' if not np.isfinite(tot) else f'{tot:g}'} | {be - bs} |")
        if (f.qu, f.kh) in r1:
            L.append(f"\nOrden de los tipos de motivo (regla 1): {' < '.join(r1[(f.qu, f.kh)]['orden'])}.")
        if (f.qu, f.kh) in r2:
            x = r2[(f.qu, f.kh)]
            L.append(f"\nTotales ocultos (regla 2): tramos {x['tramos']}; real {x['obs']}; barajado {({k: round(v, 2) for k, v in x['azar'].items()})}; p = {x['p']}; q = {x['q']:.3f}.")
        p = pathlib.Path(a.dir) / f"lectura_{f.qu}_tabla.md"
        p.write_text("\n".join(L) + "\n", encoding="utf-8"); print("escrito", p)


ap = argparse.ArgumentParser(); sub = ap.add_subparsers(dest="cmd", required=True)
s = sub.add_parser("modelo"); s.add_argument("modelo")
for name in ("r1", "r2", "r3", "post2", "post3"):
    s = sub.add_parser(name); s.add_argument("db"); s.add_argument("modelo"); s.add_argument("out")
    if name == "r3":
        s.add_argument("--parte", default="1/1")
s = sub.add_parser("r3fin"); s.add_argument("out")
s = sub.add_parser("fichas"); s.add_argument("db"); s.add_argument("modelo"); s.add_argument("out"); s.add_argument("dir")
s.add_argument("--qus", required=True)
a = ap.parse_args()
{"post2": cmd_post2, "post3": cmd_post3, "modelo": cmd_modelo, "r1": cmd_r1, "r2": cmd_r2, "r3": cmd_r3, "r3fin": cmd_r3fin, "fichas": cmd_fichas}[a.cmd](a)
