"""Linea DUALIDAD (lab/dualidad_prereg.md). Solo agregados y codigos de quipu.
uso: python -I scripts/lab_dualidad.py DB MODELO.csv OUT.json [--B 999] [--seed 20261130]
     python -I scripts/lab_dualidad.py selftest MODELO.csv        (modelo + sinteticos, sin corpus)
"""
import argparse, csv, json, math, pathlib, sqlite3, sys, time
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))
import numpy as np  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("db"); ap.add_argument("modelo"); ap.add_argument("out", nargs="?")
ap.add_argument("--posterior", action="store_true")
ap.add_argument("--B", type=int, default=999); ap.add_argument("--seed", type=int, default=20261130)
a = ap.parse_args()
rng = np.random.default_rng(a.seed)
B = a.B
MODEL_GROUPS = [(1, 2), (3, 6), (7, 12), (13, 21), (22, 24), (25, 25), (26, 26)]
RH = np.random.default_rng(7).integers(1, 2**62, 4096, dtype=np.int64).astype(np.uint64) | np.uint64(1)
# estadistico -> (nulo primario, nulo secundario)
TESTS = {"CPR": ("NS", "N1"), "BAL": ("NG", "N1"), "PS": ("NG", None), "PT": ("NG", None),
         "PGm": ("NW", "N1"), "PGx": ("NW", "N1"), "PROP": ("NW", "N1"), "ECO": ("NW", "N1")}
FAMILY = list(TESTS)


def dup_members(S, valid_min=0):
    """S: (b, k) codigos. Cuenta por fila los elementos validos cuyo codigo aparece >= 2 veces."""
    if S.shape[1] < 2:
        return np.zeros(len(S))
    S = np.sort(S, axis=1)
    eq = S[:, 1:] == S[:, :-1]
    mem = np.zeros(S.shape, bool)
    mem[:, 1:] |= eq; mem[:, :-1] |= eq
    if valid_min is not None:
        mem &= S >= valid_min
    return mem.sum(1).astype(float)


def cpr(V, C, K):
    """D1. V, C: (b, n). Parejas de contraste cuyo tipo (par ordenado de colores) se repite."""
    v0, v1, c0, c1 = V[:, :-1], V[:, 1:], C[:, :-1], C[:, 1:]
    ok = (v0 == v1) & (v0 > 0) & (c0 > 0) & (c1 > 0) & (c0 != c1)
    code = np.where(ok, c0.astype(np.int64) * K + c1, -1)
    return dup_members(code), ok.sum(1).astype(float)


def halves(M, T):
    """D2. M, T: (b, G) tamanos y totales por grupo. Mejor frontera central para BAL, PS, PT."""
    G = M.shape[1]
    lo, hi = math.ceil(G / 3), (2 * G) // 3
    cs = T.cumsum(1); tot = cs[:, -1]
    bal = np.full(len(M), -np.inf); ps = bal.copy(); pt = bal.copy()
    LT = np.log(T + 1.0)
    for b in range(lo, hi + 1):
        ta = cs[:, b - 1]; tb = tot - ta
        mx = np.maximum(ta, tb)
        bal = np.maximum(bal, np.where(mx > 0, np.minimum(ta, tb) / np.where(mx > 0, mx, 1), 0.0))
        L = min(b, G - b)
        ps = np.maximum(ps, (M[:, :L] == M[:, b:b + L]).mean(1))
        pt = np.maximum(pt, -np.abs(LT[:, :L] - LT[:, b:b + L]).mean(1))
    return bal, ps, pt


class Pairs:
    """Indices fijos para D3 y D4 a partir de los grupos resueltos (orden de primera aparicion)."""
    def __init__(self, grupo):
        g = np.asarray(grupo)
        self.groups = [np.where(g == x)[0] for x in dict.fromkeys(g.tolist()) if x != ""]
        ia, ib, fa, fb, st, m3, p = [], [], [], [], [], [], 0
        s1a, s1b = [], []
        for x, y in zip(self.groups[:-1], self.groups[1:]):
            if len(x) != len(y):
                continue
            if len(x) == 1:
                s1a.append(x[0]); s1b.append(y[0]); continue
            ia.append(x); ib.append(y); st.append(p); p += len(x)
            fa.append(np.full(len(x), x[0])); fb.append(np.full(len(x), y[0])); m3.append(len(x) >= 3)
        cat = lambda L: np.concatenate(L) if L else np.zeros(0, int)  # noqa: E731
        self.ia, self.ib, self.fa, self.fb = cat(ia), cat(ib), cat(fa), cat(fb)
        self.st, self.m3 = np.array(st, int), np.array(m3, bool)
        self.s1a, self.s1b = np.array(s1a, int), np.array(s1b, int)
        by = {}
        for ix in self.groups:
            if len(ix) >= 2:
                by.setdefault(len(ix), []).append(ix)
        self.classes = [np.stack(v) for v in by.values() if len(v) >= 2]
        self.npairs, self.ntwin = len(self.st), sum(len(c) for c in self.classes)


def paired(V, P):
    """D3. V: (b, n) con NaN en desconocidos y en <= 0. Devuelve PGm, PGx, PROP, PG1."""
    z = np.zeros(len(V))
    pg1 = (V[:, P.s1a] == V[:, P.s1b]).sum(1).astype(float) if len(P.s1a) else z
    if P.npairs == 0:
        return z, z, z, pg1
    A, Bv, FA, FB = V[:, P.ia], V[:, P.ib], V[:, P.fa], V[:, P.fb]
    eq = A == Bv
    pgm = eq.sum(1).astype(float)
    pgx = np.minimum.reduceat(eq, P.st, axis=1).sum(1).astype(float)
    with np.errstate(invalid="ignore"):
        pr = (Bv * FA == A * FB)
    allp = np.minimum.reduceat(pr, P.st, axis=1)
    noconst = np.maximum.reduceat(A != FA, P.st, axis=1) & np.minimum.reduceat(np.isfinite(A), P.st, axis=1)
    ratio = (FA != FB)[:, P.st]
    prop = (allp & noconst & ratio & P.m3[None, :]).sum(1).astype(float)
    return pgm, pgx, prop, pg1


def eco(K, P):
    """D4. K: (b, n) codigos enteros de valor (-1 = desconocido o <= 0). Grupos con gemelo identico."""
    if not P.classes:
        return np.zeros(len(K))
    H, off = [], 0
    for cl in P.classes:
        X = K[:, cl]                                   # (b, k, m)
        m = cl.shape[1]
        bad = (X < 0).any(2) | (X.max(2) == X.min(2))
        h = ((X.astype(np.uint64) + np.uint64(1)) * RH[:m]).sum(2) + np.uint64(m) * RH[m]
        h = (h >> np.uint64(1))
        sent = (np.uint64(1) << np.uint64(63)) + np.arange(off, off + cl.shape[0], dtype=np.uint64)
        H.append(np.where(bad, sent[None, :], h)); off += cl.shape[0]
    H = np.concatenate(H, axis=1)
    S = np.sort(H, axis=1)
    eq = S[:, 1:] == S[:, :-1]
    mem = np.zeros(S.shape, bool); mem[:, 1:] |= eq; mem[:, :-1] |= eq
    return mem.sum(1).astype(float)


def evaluate(valor, color, grupo):
    """Devuelve {(estadistico, nulo): vector (B+1,) con el real en la fila 0} y descriptores."""
    valor = np.asarray(valor, float); n = len(valor)
    g = np.asarray(grupo)
    names = [x for x in dict.fromkeys(g.tolist()) if x != ""]
    gid = np.array([names.index(x) if x != "" else len(names) for x in g]) if n else np.zeros(0, int)
    codes = {c: i + 1 for i, c in enumerate(sorted(set(color) - {""}))}
    c = np.array([codes.get(x, 0) for x in color]); K = len(codes) + 1
    R, info = {}, {"n": int(n), "grupos": len(names)}

    p1 = np.argsort(rng.random((B, n)), axis=1)
    slots = np.argsort(gid, kind="stable")
    pw = np.empty((B, n), int)
    pw[:, slots] = slots[np.argsort(gid[slots][None, :] + rng.random((B, n)), axis=1)]
    ident = np.arange(n)[None, :]
    P1 = np.vstack([ident, p1]); PW = np.vstack([ident, pw])

    # D1
    sh = rng.integers(0, n, B)  # incluye el desfase 0: con pocos desfases distintos, excluirlo infla
    CS = np.vstack([c[None, :], c[(np.arange(n)[None, :] + sh[:, None]) % n]])
    r_ns, k_ns = cpr(valor[None, :], CS, K)
    r_n1, _ = cpr(valor[P1], c[P1], K)
    R["CPR", "NS"], R["CPR", "N1"] = r_ns, r_n1
    info["contraste"] = float(k_ns[0])

    # D2
    keep = np.isfinite(valor) & (g != "")
    v2, g2 = valor[keep], gid[keep]
    u = [x for x in dict.fromkeys(g2.tolist())]
    info["G2"] = len(u); info["completa"] = bool(keep.all())
    if len(u) >= 4:
        remap = {x: i for i, x in enumerate(u)}
        gi = np.array([remap[x] for x in g2]); G = len(u)
        o = np.argsort(gi, kind="stable"); vs = v2[o]
        M = np.bincount(gi, minlength=G).astype(float)
        st = np.concatenate([[0], np.cumsum(M)[:-1]]).astype(int)
        T = np.add.reduceat(vs, st)
        pg = np.vstack([np.arange(G)[None, :], np.argsort(rng.random((B, G)), axis=1)])
        bal, ps, pt = halves(M[pg], T[pg])
        R["BAL", "NG"], R["PS", "NG"], R["PT", "NG"] = bal, ps, pt
        pc = np.vstack([np.arange(len(vs))[None, :], np.argsort(rng.random((B, len(vs))), axis=1)])
        Tn = np.add.reduceat(vs[pc], st, axis=1)
        R["BAL", "N1"] = halves(np.broadcast_to(M, Tn.shape), Tn)[0]

    # D3 y D4
    P = Pairs(grupo)
    vp = np.where(valor > 0, valor, np.nan)
    info["parejas"] = P.npairs; info["clase_gemelos"] = P.ntwin
    if P.npairs > 0 or len(P.s1a) > 0:
        for nul, PP in (("NW", PW), ("N1", P1)):
            pgm, pgx, prop, pg1 = paired(vp[PP], P)
            if P.npairs > 0:
                R["PGm", nul], R["PGx", nul] = pgm, pgx
                if P.m3.any():
                    R["PROP", nul] = prop
            if nul == "N1" and len(P.s1a) > 0:
                R["PG1", "N1"] = pg1
    if P.classes:
        fin = np.isfinite(vp)
        uq, inv = np.unique(vp[fin], return_inverse=True)
        kc = np.full(n, -1, np.int64); kc[fin] = inv
        R["ECO", "NW"], R["ECO", "N1"] = eco(kc[PW], P), eco(kc[P1], P)
    return R, info


pv = lambda x: float(((x[1:] >= x[0] - 1e-12).sum() + 1) / (len(x)))  # noqa: E731


def summarize(R):
    return {f"{s}|{nul}": {"obs": float(x[0]), "azar": float(x[1:].mean()), "p": pv(x)} for (s, nul), x in R.items()}


def bh(ps):
    ps = np.asarray(ps); m = len(ps); q = np.empty(m); prev = 1.0
    for rank, i in zip(range(m, 0, -1), np.argsort(ps)[::-1]):
        prev = min(prev, ps[i] * m / rank); q[i] = prev
    return q


def load_model(path):
    rows = [r for r in csv.DictReader(open(path, encoding="utf-8-sig")) if "." not in r["cuerda"]]
    mv = np.array([float(r["valor"]) for r in rows]); mc = [r["color_ascher"] for r in rows]
    mg = [next(str(i) for i, (lo, hi) in enumerate(MODEL_GROUPS) if lo <= int(r["cuerda"]) <= hi) for r in rows]
    return mv, mc, mg


def run(fichas, proc):
    """fichas: iterable de (qu, kh, valor, color, grupo). Devuelve el resumen completo."""
    res, AGG, AGGc = [], {}, {}
    for qu, kh, valor, color, grupo in fichas:
        R, info = evaluate(valor, color, grupo)
        for k, x in R.items():
            AGG[k] = AGG.get(k, 0) + x
            if info["completa"] and k[0] in ("BAL", "PS", "PT"):
                AGGc[k] = AGGc.get(k, 0) + x
        r = {"qu": qu, "kh": kh, "proc": proc.get(qu) or "sin procedencia", **info, "t": summarize(R)}
        res.append(r)
    out = {"pruebas": {}}
    for s, (prim, sec) in list(TESTS.items()) + [("PG1", ("N1", None))]:
        key = f"{s}|{prim}"
        el = [r for r in res if key in r["t"]]
        d = {"nulo_primario": prim, "fichas": len(el)}
        if el:
            ps = np.array([r["t"][key]["p"] for r in el]); q = bh(ps)
            for r, qi in zip(el, q):
                r["t"][key]["q"] = float(qi)
            x = AGG[s, prim]
            d.update(real=float(x[0]), azar=float(x[1:].mean()), p=pv(x), sig_bh=int((q < 0.05).sum()),
                     p_lt_05=int((ps < 0.05).sum()), esperadas_p05=0.05 * len(el),
                     fichas_obs_pos=int(sum(r["t"][key]["obs"] > 0 for r in el)))
            if sec and (s, sec) in AGG:
                y = AGG[s, sec]; k2 = f"{s}|{sec}"
                p2 = np.array([r["t"][k2]["p"] for r in el if k2 in r["t"]])
                d["secundario"] = {"nulo": sec, "real": float(y[0]), "azar": float(y[1:].mean()), "p": pv(y),
                                   "sig_bh": int((bh(p2) < 0.05).sum()), "p_lt_05": int((p2 < 0.05).sum())}
            if (s, prim) in AGGc:
                z = AGGc[s, prim]
                d["solo_completas"] = {"fichas": int(sum(r["completa"] for r in el)), "real": float(z[0]),
                                       "azar": float(z[1:].mean()), "p": pv(z)}
            by = {}
            for r in el:
                if r["t"][key]["q"] < 0.05:
                    by[r["proc"]] = by.get(r["proc"], 0) + 1
            d["sig_por_procedencia"] = dict(sorted(by.items(), key=lambda kv: -kv[1]))
        out["pruebas"][s] = d
    for r in res:
        prim = [(s, r["t"].get(f"{s}|{TESTS[s][0]}")) for s in FAMILY]
        r["sig"] = [s for s, t in prim if t and t.get("q", 1) < 0.05]
        r["pmin"] = min([t["p"] for _, t in prim if t] or [1.0])
    rank = sorted(res, key=lambda r: (-len(r["sig"]), r["pmin"]))
    seen, top = set(), []
    for r in rank:
        if r["qu"] not in seen and r["sig"]:
            seen.add(r["qu"]); top.append(r)
    out["quipus_con_alguna_sig"] = len(top)
    out["top"] = top[:15]
    return out, res


def show(out):
    for s, d in out["pruebas"].items():
        if d["fichas"] == 0:
            print(f"{s:5s} sin fichas"); continue
        sec = d.get("secundario"); sc = d.get("solo_completas")
        print(f"{s:5s} [{d['nulo_primario']}] fichas {d['fichas']:3d} real {d['real']:.2f} azar {d['azar']:.2f} p {d['p']:.3f} "
              f"BH {d['sig_bh']} p<.05 {d['p_lt_05']}/{d['esperadas_p05']:.1f}" +
              (f" | [{sec['nulo']}] azar {sec['azar']:.2f} p {sec['p']:.3f} BH {sec['sig_bh']}" if sec else "") +
              (f" | completas {sc['fichas']}: {sc['real']:.2f}/{sc['azar']:.2f} p {sc['p']:.3f}" if sc else ""))


t0 = time.time()
mv, mc, mg = load_model(a.modelo)
Rm, im = evaluate(mv, mc, mg)
modelo = {**im, "t": summarize(Rm)}

if a.db == "selftest":
    print("MODELO", json.dumps(modelo, ensure_ascii=False))
    cols = ["A", "B", "C", "D"]
    # nulos: valores, colores y grupos independientes; 120 fichas
    nul = []
    for i in range(120):
        gs = rng.integers(2, 5, 12); n = int(gs.sum())
        nul.append((f"N{i}", "k", rng.integers(1, 6, n).astype(float), list(rng.choice(cols, n)),
                    np.repeat([f"g{j}" for j in range(12)], gs)))
    out, _ = run(nul, {}); print("--- sinteticos nulos (ningun p agregado deberia ser pequeno)"); show(out)
    # plantados: dos mitades identicas (6 grupos + los mismos 6), parejas de contraste repetidas
    pl = []
    for i in range(40):
        gs = rng.integers(2, 5, 6); n = int(gs.sum())
        v = rng.integers(1, 9, n).astype(float)
        col = np.array(list(rng.choice(cols, n)))
        v[0:2] = 7; col[0:2] = ["A", "B"]; v[-2:] = 3; col[-2:] = ["A", "B"]
        pl.append((f"P{i}", "k", np.concatenate([v, v]), list(col) * 2,
                   np.repeat([f"g{j}" for j in range(12)], np.concatenate([gs, gs]))))
    out, _ = run(pl, {}); print("--- sinteticos plantados (mitades identicas: deberian salir positivos)"); show(out)
    # plantado D3: grupos consecutivos proporcionales
    pp = []
    for i in range(40):
        v = []
        for j in range(5):
            x = rng.permutation(np.arange(1, 5)).astype(float); v += [x, x * 2]
        n = 40
        pp.append((f"Q{i}", "k", np.concatenate(v), list(rng.choice(cols, n)), np.repeat([f"g{j}" for j in range(10)], 4)))
    out, _ = run(pp, {}); print("--- sinteticos proporcionales (PROP deberia salir positivo)"); show(out)
    sys.exit(0)

from quipu.data import load_fichas  # noqa: E402
con = sqlite3.connect(f"file:{a.db}?mode=ro", uri=True)
proc = dict(con.execute("select codigo_qu, procedencia from quipus"))
todas = load_fichas(a.db)
eleg = [(f.qu, f.kh, f.valor, f.color.tolist(), f.grupo.tolist()) for f in todas
        if f.n_known >= 10 and len(set(f.grupo.tolist()) - {""}) >= 2]
def posterior(fichas):
    """POSTERIOR (tras ver los resultados): controles sobre el positivo de D3a (PGm)."""
    from types import SimpleNamespace as NS_
    r2 = np.random.default_rng(a.seed + 1)
    names = ["P1_NGs", "P3_noMonot_NW", "P2_paridad"]
    AGG = {k: 0 for k in names}; rows = []
    tot = {"PGm_real": 0.0, "PGm_ordenado_desc": 0.0, "PGm_en_parejas_noMonot": 0.0, "parejas": 0, "parejas_noMonot": 0,
           "identicas": 0, "identicas_en_racha": 0, "identicas_no_constantes": 0}
    for qu, kh, valor, color, grupo in fichas:
        P = Pairs(grupo)
        if P.npairs == 0:
            continue
        n = len(valor); vp = np.where(valor > 0, valor, np.nan); ident = np.arange(n)
        eq = (vp[P.ia] == vp[P.ib])
        c = np.add.reduceat(eq.astype(float), P.st)
        ends = np.append(P.st[1:], len(P.ia))
        # indice del primer grupo de cada pareja
        ks = [k for k, (x, y) in enumerate(zip(P.groups[:-1], P.groups[1:])) if len(x) == len(y) and len(x) >= 2]
        ks = np.array(ks)
        # P1: barajar grupos enteros dentro de su clase de tamano (conserva el orden interno de cada grupo)
        Pn = np.tile(ident, (B + 1, 1))
        for cl in P.classes:
            o = np.argsort(r2.random((B, cl.shape[0])), axis=1)
            Pn[1:, cl.ravel()] = cl[o].reshape(B, -1)
        x1 = paired(vp[Pn], P)[0]
        # P3: solo parejas con los dos grupos completos y no monotonos; nulo NW
        keep = []
        for j, (s0, e0) in enumerate(zip(P.st, ends)):
            ok = True
            for ix in (P.ia[s0:e0], P.ib[s0:e0]):
                d = np.diff(vp[ix])
                ok &= bool(np.isfinite(vp[ix]).all() and (d > 0).any() and (d < 0).any())
            keep.append(ok)
        keep = np.array(keep)
        x3 = np.zeros(B + 1)
        if keep.any():
            sel = np.concatenate([np.arange(s0, e0) for s0, e0, k_ in zip(P.st, ends, keep) if k_])
            ln = (ends - P.st)[keep]
            Q = NS_(ia=P.ia[sel], ib=P.ib[sel], fa=P.fa[sel], fb=P.fb[sel], st=np.concatenate([[0], np.cumsum(ln)[:-1]]).astype(int),
                    m3=P.m3[keep], s1a=np.zeros(0, int), s1b=np.zeros(0, int), npairs=int(keep.sum()))
            g = np.asarray(grupo); nm = [x for x in dict.fromkeys(g.tolist()) if x != ""]
            gid = np.array([nm.index(x) if x != "" else len(nm) for x in g])
            slots = np.argsort(gid, kind="stable"); pw = np.empty((B, n), int)
            pw[:, slots] = slots[np.argsort(gid[slots][None, :] + r2.random((B, n)), axis=1)]
            x3 = paired(vp[np.vstack([ident[None, :], pw])], Q)[0]
        # ordenado descendente
        vs = vp.copy()
        for ix in P.groups:
            vs[ix] = -np.sort(-vp[ix])
        srt = paired(vs[None, :], P)[0][0]
        # P2: paridad (parejas que empiezan en grupo par frente a impar); nulo: permutar los conteos entre parejas
        par = (ks % 2 == 0)
        cp = np.vstack([c[None, :], c[np.argsort(r2.random((B, len(c))), axis=1)]])
        x2 = np.abs(cp[:, par].sum(1) - cp[:, ~par].sum(1))
        # parejas identicas: aisladas o en racha
        full = np.minimum.reduceat(eq, P.st)
        kid = set(ks[full].tolist())
        racha = sum(1 for k in kid if (k - 1 in kid) or (k + 1 in kid))
        noconst = sum(1 for j in np.where(full)[0] if np.nanmax(vp[P.ia[P.st[j]:ends[j]]]) != np.nanmin(vp[P.ia[P.st[j]:ends[j]]]))
        tot["PGm_real"] += c.sum(); tot["PGm_ordenado_desc"] += srt; tot["PGm_en_parejas_noMonot"] += x3[0]
        tot["parejas"] += P.npairs; tot["parejas_noMonot"] += int(keep.sum())
        tot["identicas"] += int(full.sum()); tot["identicas_en_racha"] += racha; tot["identicas_no_constantes"] += noconst
        for k, x in zip(names, (x1, x3, x2)):
            AGG[k] = AGG[k] + x
        sd = lambda x: float((x[0] - x[1:].mean()) / x[1:].std()) if x[1:].std() > 0 else 0.0  # noqa: E731
        rows.append({"qu": qu, "kh": kh, "PGm": float(c.sum()), "ordenado": float(srt), "parejas": P.npairs,
                     "noMonot": int(keep.sum()), "P1": [float(x1[0]), float(x1[1:].mean()), pv(x1), sd(x1)],
                     "P3": [float(x3[0]), float(x3[1:].mean()), pv(x3), sd(x3)],
                     "P2": [float(x2[0]), float(x2[1:].mean()), pv(x2)], "identicas": int(full.sum()), "racha": racha})
    agg = {k: {"real": float(x[0]), "azar": float(x[1:].mean()), "p": pv(x)} for k, x in AGG.items()}
    return {"agregado": agg, "totales": tot, "fichas": rows}


if a.posterior:
    po = posterior(eleg)
    prev = json.load(open(a.out.replace("_posterior", ""), encoding="utf-8"))
    sig = {(r["qu"], r["kh"]) for r in prev["fichas"] if "PGm" in r["sig"]}
    for r in po["fichas"]:
        r["sig_PGm"] = (r["qu"], r["kh"]) in sig; r["proc"] = proc.get(r["qu"]) or "sin procedencia"
    S = [r for r in po["fichas"] if r["sig_PGm"]]
    po["en_las_sig"] = {"fichas": len(S), "P1_p_lt_05": sum(r["P1"][2] < 0.05 for r in S),
                        "P3_p_lt_05": sum(r["P3"][2] < 0.05 for r in S), "P3_con_parejas": sum(r["noMonot"] > 0 for r in S),
                        "ambos": sum(r["P1"][2] < 0.05 and r["P3"][2] < 0.05 for r in S),
                        "P2_p_lt_05": sum(r["P2"][2] < 0.05 for r in S)}
    po["todas"] = {"fichas": len(po["fichas"]), "P1_p_lt_05": sum(r["P1"][2] < 0.05 for r in po["fichas"]),
                   "P3_p_lt_05": sum(r["P3"][2] < 0.05 for r in po["fichas"]),
                   "P2_p_lt_05": sum(r["P2"][2] < 0.05 for r in po["fichas"])}
    json.dump(po, open(a.out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(json.dumps({k: po[k] for k in po if k != "fichas"}, ensure_ascii=False, indent=1))
    print("--- sig PGm con P1 y P3 < 0.05, por z de P3")
    for r in sorted([r for r in S if r["P1"][2] < 0.05 and r["P3"][2] < 0.05], key=lambda r: -r["P3"][3]):
        print(r["qu"], r["kh"], r["proc"][:28], "PGm", r["PGm"], "ord", r["ordenado"], "parejas", r["parejas"], r["noMonot"],
              "P1", [round(x, 2) for x in r["P1"]], "P3", [round(x, 2) for x in r["P3"]], "P2", round(r["P2"][2], 3),
              "id", r["identicas"], r["racha"])
    sys.exit(0)


out, res = run(eleg, proc)
out = {"B": B, "seed": a.seed, "fichas_total": len(todas), "fichas_elegibles_base": len(eleg), "modelo": modelo,
       **out, "segundos": round(time.time() - t0, 1)}
pathlib.Path(a.out).parent.mkdir(parents=True, exist_ok=True)
json.dump({**out, "fichas": res}, open(a.out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("MODELO", json.dumps(modelo["t"], ensure_ascii=False))
print("fichas", len(todas), "elegibles", len(eleg), "seg", out["segundos"])
show(out)
print("--- sig por procedencia")
for s, d in out["pruebas"].items():
    if d.get("sig_por_procedencia"):
        print(s, d["sig_por_procedencia"])
print("--- top", out["quipus_con_alguna_sig"])
for r in out["top"]:
    print(r["qu"], r["kh"], r["proc"][:28], "n", r["n"], "g", r["grupos"], "sig", r["sig"],
          {k: (v["obs"], round(v["azar"], 2), v["p"]) for k, v in r["t"].items()
           if k.split("|")[0] in r["sig"] and k.split("|")[1] == TESTS[k.split("|")[0]][0]})
