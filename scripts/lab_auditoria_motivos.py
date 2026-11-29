"""Auditoría adversarial de la afirmación AABB / ABAB / ABBA (lab_motivos_control.py). Implementación independiente.
Solo agregados y códigos de quipu. No escribe valores de cuerdas.
uso: python -I scripts/lab_auditoria_motivos.py DB OUT.json [--B 999] [--seed 7731] [--Br 199]
"""
import argparse, json, pathlib, sqlite3, sys, time
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))
import numpy as np  # noqa: E402
from quipu.data import load_fichas  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("db"); ap.add_argument("out")
ap.add_argument("--B", type=int, default=999); ap.add_argument("--seed", type=int, default=7731)
ap.add_argument("--Br", type=int, default=199)
a = ap.parse_args()
rng = np.random.default_rng(a.seed)
B = a.B
MOT = ["AABB", "ABAB", "ABBA", "Abbb", "bbbA", "AAAA"]
T0 = time.time()


# ---------- piezas propias ----------
def segmentos(g):
    """Tramos máximos de cuerdas consecutivas con el mismo grupo no vacío -> lista (ini, fin_exclusivo)."""
    out, i, n = [], 0, len(g)
    while i < n:
        j = i + 1
        while j < n and g[j] == g[i]:
            j += 1
        if g[i] != "":
            out.append((i, j))
        i = j
    return out


def ventanas(segs):
    w, sw = [], []
    for k, (s, e) in enumerate(segs):
        for i in range(s, e - 3):
            w.append(i); sw.append(k)
    return np.array(w, int), np.array(sw, int)


def mascaras(V, w):
    """V (R, n); w inicios de ventana -> dict motivo -> bool (R, nw)."""
    X = V[:, w[:, None] + np.arange(4)[None, :]]
    x0, x1, x2, x3 = X[..., 0], X[..., 1], X[..., 2], X[..., 3]
    with np.errstate(invalid="ignore"):
        ok = (x0 > 0) & (x1 > 0) & (x2 > 0) & (x3 > 0)
        return {"AABB": ok & (x0 == x1) & (x2 == x3) & (x0 != x2),
                "ABAB": ok & (x0 == x2) & (x1 == x3) & (x0 != x1),
                "ABBA": ok & (x0 == x3) & (x1 == x2) & (x0 != x1),
                "Abbb": ok & (x0 > x1) & (x1 == x2) & (x2 == x3),
                "bbbA": ok & (x3 > x2) & (x0 == x1) & (x1 == x2),
                "AAAA": ok & (x0 == x1) & (x1 == x2) & (x2 == x3)}, ok


def pasajes(M, sw):
    """Nº de pasajes: ventanas del motivo que no solapan (desfase <=3, mismo tramo) con una anterior del mismo motivo."""
    prev = np.zeros_like(M)
    for k in (1, 2, 3):
        if M.shape[1] > k:
            same = sw[k:] == sw[:-k]
            prev[:, k:] |= M[:, :-k] & same[None, :]
    return (M & ~prev).sum(1)


def perm_por_clave(keys, R):
    """R permutaciones uniformes e independientes dentro de cada bloque de clave (clave None = fija)."""
    n = len(keys)
    out = np.tile(np.arange(n), (R, 1))
    bl = {}
    for i, k in enumerate(keys):
        if k is not None:
            bl.setdefault(k, []).append(i)
    for idx in bl.values():
        if len(idx) > 1:
            idx = np.array(idx)
            out[:, idx] = idx[np.argsort(rng.random((R, len(idx))), axis=1)]
    return out


def stats(V, w, sw, nonmono_w, seg_first):
    """(R, 24): 6 conteos de ventanas, 6 pasajes, 6 tramos con >=1, 6 conteos en tramos no monótonos."""
    R = V.shape[0]
    if len(w) == 0:
        return np.zeros((R, 24), np.int32)
    M, _ = mascaras(V, w)
    c = [M[m].sum(1) for m in MOT]
    p = [pasajes(M[m], sw) for m in MOT]
    s = [np.logical_or.reduceat(M[m], seg_first, axis=1).sum(1) for m in MOT]
    q = [(M[m] & nonmono_w[None, :]).sum(1) for m in MOT]
    return np.stack(c + p + s + q, 1).astype(np.int32)


def resumen(real, null):
    """real escalar, null (B,) -> dict."""
    return {"real": float(real), "azar": round(float(null.mean()), 1),
            "razon": round(float(real / max(null.mean(), 1e-9)), 2),
            "p_sup": float(((null >= real).sum() + 1) / (len(null) + 1)),
            "p_inf": float(((null <= real).sum() + 1) / (len(null) + 1))}


def bloque(S, sel=None, cols=range(6)):
    """S (F, B+1, K) -> resumen agregado sobre fichas sel para columnas cols (nombres MOT)."""
    A = (S if sel is None else S[sel]).sum(0)
    return {MOT[j % 6]: resumen(A[0, j], A[1:, j]) for j in cols}


def asim(S, sel=None, off=0):
    A = (S if sel is None else S[sel]).sum(0).astype(float)
    out = {}
    for name, t in (("AABB+ABAB-2ABBA", A[:, off] + A[:, off + 1] - 2 * A[:, off + 2]),
                    ("AABB-ABBA", A[:, off] - A[:, off + 2]), ("ABAB-ABBA", A[:, off + 1] - A[:, off + 2])):
        out[name] = resumen(t[0], t[1:])
    return out


def recortado(C, k=3):
    """C (F, R): suma sobre fichas quitando las k mayores EN CADA réplica (real y azar tratadas igual)."""
    t = np.sort(C, axis=0)[:-k].sum(0)
    return resumen(t[0], t[1:])


# ---------- 2. perm_within del equipo (copia literal para probarla; no se importa porque el script corre al importar) ----
def perm_within_equipo(g, Bn, rg):
    n = len(g)
    key = np.unique(g, return_inverse=True)[1].astype(float)
    key[g == ""] = -1 - np.arange(n)[g == ""]
    r = rg.random((Bn, n))
    order0 = np.argsort(key, kind="stable")
    out = np.empty((Bn, n), int)
    idx = np.lexsort((r, np.broadcast_to(key, (Bn, n))), axis=1)
    out[:, order0] = idx
    return out, key


def prueba_perm_equipo():
    g = np.array(["x", "x", "", "y", "y", "x", "", "y", "x", "z", "z", "z", ""])  # grupo x e y partidos, sin grupo
    R = 48000
    P, key = perm_within_equipo(g, R, np.random.default_rng(a.seed + 1))
    conserva = bool((key[P] == key[None, :]).all())
    fijas = bool((P[:, g == ""] == np.arange(len(g))[g == ""][None, :]).all())
    biy = bool((np.sort(P, 1) == np.arange(len(g))[None, :]).all())
    ix = np.where(g == "x")[0]  # 4 cuerdas -> 24 permutaciones equiprobables
    code = np.zeros(R, int)
    pos = {v: k for k, v in enumerate(ix)}
    for c in ix:
        code = code * 4 + np.vectorize(pos.get)(P[:, c])
    cnt = np.unique(code, return_counts=True)[1]
    chi = float(((cnt - R / 24) ** 2 / (R / 24)).sum())
    return {"conserva_grupo": conserva, "sin_grupo_fijas": fijas, "es_biyeccion": biy, "perms_distintas_grupo4": int(len(cnt)),
            "chi2_uniformidad_gl23": round(chi, 1), "chi2_critico_0.001": 49.7}


# ---------- 4. sintético ----------
def sintetico():
    rs = np.random.default_rng(a.seed + 2)
    out = {}
    for modo in ("iid", "ordenado", "periodo2"):
        tot = np.zeros((301, 6))
        for _ in range(150):
            ng = rs.integers(3, 9)
            g, v = [], []
            for k in range(ng):
                m = int(rs.integers(4, 13))
                x = rs.integers(1, 5, m).astype(float)
                if modo == "ordenado":
                    x = np.sort(x)[::-1]
                if modo == "periodo2":
                    x = np.resize(rs.choice(np.arange(1, 5), 2, replace=False).astype(float), m)
                g += [f"g{k}"] * m; v += list(x)
            g = np.array(g); v = np.array(v)
            w, sw = ventanas(segmentos(g))
            P = perm_por_clave(list(g), 300)
            M, _ = mascaras(np.vstack([v[None], v[P]]), w)
            tot += np.stack([M[m].sum(1) for m in MOT], 1)
        out[modo] = {MOT[j]: resumen(tot[0, j], tot[1:, j]) for j in range(3)}
    return out


# ---------- carga ----------
con = sqlite3.connect(f"file:{a.db}?mode=ro", uri=True)
proc = dict(con.execute("select codigo_qu, procedencia from quipus"))
fichas = []
for f in load_fichas(a.db):
    g = np.asarray(f.grupo.tolist())
    if f.n_known >= 10 and len(set(g.tolist()) - {""}) >= 2:
        fichas.append((f, g))
F = len(fichas)
S_grp = np.zeros((F, B + 1, 24), np.int32)   # barajado dentro del grupo_uid (el del equipo)
S_seg = np.zeros((F, B + 1, 24), np.int32)   # barajado dentro del tramo contiguo
S_col = np.zeros((F, B + 1, 24), np.int32)   # barajado dentro de grupo x color (conserva la relación color-valor)
S_kn = np.zeros((F, B + 1, 24), np.int32)    # barajado dentro del grupo solo de cuerdas con valor > 0 (las demás fijas)
S_run = np.zeros((F, a.Br + 1, 6), np.int32)  # barajado de RACHAS de valor dentro del tramo (conserva repeticiones adyacentes)
diag = {"grupos_no_contiguos": 0, "grupos": 0, "fichas_con_grupo_partido": 0, "cuerdas_sin_grupo": 0, "cuerdas": 0,
        "tramos_ge4": 0, "tramos_monotonos": 0, "ventanas_validas": 0}
col_pat = {m: {} for m in ("AABB", "ABAB", "ABBA", "todas")}
dir_aabb = {"desc": 0, "asc": 0}
vmax = {m: [] for m in ("AABB", "ABAB", "ABBA")}
mono_tipo = {"desc": 0, "asc": 0}
aabb_en_mono = 0
long_abab = []  # longitud (en cuerdas) de cada pasaje periódico ABAB real


def patron_color(c):
    if "" in c:
        return "color_desconocido"
    a0, b0, c0, d0 = c
    if a0 == b0 == c0 == d0:
        return "cccc (un solo color)"
    if a0 == c0 and b0 == d0:
        return "c1c2c1c2 (alterna)"
    if a0 == b0 and c0 == d0:
        return "c1c1c2c2 (pares)"
    if a0 == d0 and b0 == c0:
        return "c1c2c2c1 (espejo)"
    return "otro"


for fi, (f, g) in enumerate(fichas):
    v = f.valor
    n = f.n
    segs = segmentos(g)
    w, sw = ventanas(segs)
    # diagnóstico de grupos
    ug = set(g.tolist()) - {""}
    nseg_por_g = {}
    for (s, e) in segs:
        nseg_por_g[g[s]] = nseg_por_g.get(g[s], 0) + 1
    part = sum(1 for k in nseg_por_g.values() if k > 1)
    diag["grupos"] += len(ug); diag["grupos_no_contiguos"] += part; diag["fichas_con_grupo_partido"] += int(part > 0)
    diag["cuerdas_sin_grupo"] += int((g == "").sum()); diag["cuerdas"] += n
    # monotonía por tramo (sobre valores conocidos > 0)
    mono = np.zeros(len(segs), bool)
    for k, (s, e) in enumerate(segs):
        if e - s >= 4:
            diag["tramos_ge4"] += 1
            x = v[s:e]
            x = x[np.isfinite(x) & (x > 0)]
            if len(x) >= 4:
                d = np.diff(x)
                if (d != 0).any() and ((d <= 0).all() or (d >= 0).all()):
                    mono[k] = True
                    mono_tipo["desc" if (d <= 0).all() else "asc"] += 1
    diag["tramos_monotonos"] += int(mono.sum())
    if len(w) == 0:
        continue
    nonmono_w = ~mono[sw]
    seg_first = np.r_[0, np.where(np.diff(sw) != 0)[0] + 1]
    # reales: color, dirección, magnitudes, pasajes periódicos
    Mr, okr = mascaras(v[None, :], w)
    diag["ventanas_validas"] += int(okr.sum())
    aabb_en_mono += int((Mr["AABB"][0] & ~nonmono_w).sum())
    for j in np.where(okr[0])[0]:
        pc = patron_color(tuple(f.color[w[j]:w[j] + 4].tolist()))
        col_pat["todas"][pc] = col_pat["todas"].get(pc, 0) + 1
        for m in ("AABB", "ABAB", "ABBA"):
            if Mr[m][0, j]:
                col_pat[m][pc] = col_pat[m].get(pc, 0) + 1
                vmax[m].append(float(np.max(v[w[j]:w[j] + 4])))
        if Mr["AABB"][0, j]:
            dir_aabb["desc" if v[w[j]] > v[w[j] + 2] else "asc"] += 1
    ab = Mr["ABAB"][0]
    j = 0
    while j < len(w):
        if ab[j]:
            k = j
            while k + 1 < len(w) and ab[k + 1] and sw[k + 1] == sw[j]:
                k += 1
            long_abab.append(k - j + 4); j = k + 1
        else:
            j += 1
    # nulos
    kg = [x if x != "" else None for x in g.tolist()]
    segid = [None] * n
    for k, (s, e) in enumerate(segs):
        for i in range(s, e):
            segid[i] = k
    kc = [None if x is None else (x, c) for x, c in zip(kg, f.color.tolist())]
    with np.errstate(invalid="ignore"):
        kk = [x if (x is not None and v[i] > 0) else None for i, x in enumerate(kg)]
    for S, keys in ((S_grp, kg), (S_seg, segid), (S_col, kc), (S_kn, kk)):
        P = perm_por_clave(keys, B)
        S[fi] = stats(np.vstack([v[None, :], v[P]]), w, sw, nonmono_w, seg_first)
    # nulo de rachas: dentro de cada tramo se reordenan las rachas de valores iguales (bloques indivisibles)
    tot = np.zeros((a.Br + 1, 6), np.int64)
    for (s, e) in segs:
        L = e - s
        if L < 4:
            continue
        x = v[s:e].copy()
        bad = ~(np.isfinite(x) & (x > 0))
        x[bad] = -1.0 - np.arange(bad.sum())  # desconocidas / cero: fichas únicas, nunca forman motivo
        cut = np.r_[0, np.where(np.diff(x) != 0)[0] + 1]
        bv = x[cut]; blen = np.diff(np.r_[cut, L])
        ww = np.arange(L - 3)
        if len(bv) == L and len(np.unique(bv)) == L:
            continue  # sin ninguna repetición: ningún motivo posible bajo ningún orden
        Pm = np.argsort(rng.random((a.Br, len(bv))), axis=1)
        seqs = np.repeat(bv[Pm].ravel(), blen[Pm].ravel()).reshape(a.Br, L)
        M, _ = mascaras(np.vstack([x[None, :], seqs]), ww)
        tot += np.stack([M[m].sum(1) for m in MOT], 1)
    S_run[fi] = tot

t_loop = time.time() - T0

# ---------- informe ----------
res = {"fichas": F, "B": B, "seed": a.seed, "diagnostico_grupos": diag}
res["1_reproduccion"] = {"dentro_del_grupo_uid": bloque(S_grp), "dentro_del_tramo_contiguo": bloque(S_seg),
                         "dentro_del_grupo_solo_valores_gt0": bloque(S_kn)}
res["2_perm_within_equipo"] = prueba_perm_equipo()

real = S_grp[:, 0, :].astype(int)
c3 = {}
for j, m in enumerate(MOT[:3]):
    A = S_grp.sum(0)
    ind = (S_grp[:, :, j] > 0).sum(0)
    top = np.argsort(-real[:, j])[:3]
    rest = np.setdiff1d(np.arange(F), top)
    c3[m] = {"ventanas": resumen(A[0, j], A[1:, j]),
             "pasajes_sin_solape": resumen(A[0, 6 + j], A[1:, 6 + j]),
             "tramos_de_grupo_con_al_menos_1": resumen(A[0, 12 + j], A[1:, 12 + j]),
             "fichas_con_al_menos_1": resumen(ind[0], ind[1:]),
             "top3_fichas": [{"qu": fichas[i][0].qu, "kh": fichas[i][0].kh, "ventanas": int(real[i, j]),
                              "procedencia": proc.get(fichas[i][0].qu) or "sin procedencia"} for i in top],
             "recortado_sin_las_3_fichas_mayores_de_cada_replica": recortado(S_grp[:, :, j]),
             "nulo_de_rachas_fichas_con_al_menos_1": resumen((S_run[:, 0, j] > 0).sum(), (S_run[:, 1:, j] > 0).sum(0)),
             "nulo_de_rachas_recortado": recortado(S_run[:, :, j]),
             "cuota_top3": round(float(real[top, j].sum() / max(real[:, j].sum(), 1)), 3),
             "sin_top3": bloque(S_grp, rest, [j])[m]}
top_any = np.argsort(-(real[:, 0] + real[:, 1]))[:3]
rest_any = np.setdiff1d(np.arange(F), top_any)
ind3 = (S_grp[:, :, :3] > 0)
ti = (ind3[:, :, 0].sum(0) + ind3[:, :, 1].sum(0) - 2 * ind3[:, :, 2].sum(0)).astype(float)
c3["asimetria_por_fichas (nº fichas con AABB + con ABAB - 2 con ABBA)"] = resumen(ti[0], ti[1:])
c3["asimetria_pasajes"] = asim(S_grp, None, 6)
c3["asimetria_tramos"] = asim(S_grp, None, 12)
c3["asimetria_ventanas_sin_top3_(AABB+ABAB)"] = asim(S_grp, rest_any, 0)
c3["longitud_pasajes_ABAB_reales"] = {"n_pasajes": len(long_abab), "de_4_cuerdas": int(sum(1 for x in long_abab if x == 4)),
                                      "de_5_a_7": int(sum(1 for x in long_abab if 5 <= x <= 7)),
                                      "de_8_o_mas": int(sum(1 for x in long_abab if x >= 8)),
                                      "max": int(max(long_abab) if long_abab else 0)}
res["3_solapes_y_concentracion"] = c3

res["4_asimetria_directa"] = {"dentro_del_grupo_uid": asim(S_grp), "dentro_del_tramo_contiguo": asim(S_seg),
                              "solo_valores_gt0": asim(S_kn), "sintetico": sintetico(),
                              "nulo_de_rachas (conserva repeticiones adyacentes)":
                                  {**{MOT[j]: resumen(S_run.sum(0)[0, j], S_run.sum(0)[1:, j]) for j in range(6)},
                                   "asimetria": asim(S_run)}}

res["5_orden"] = {"tramos_ge4": diag["tramos_ge4"], "tramos_monotonos": diag["tramos_monotonos"], "monotonos_por_sentido": mono_tipo,
                  "AABB_reales_en_tramos_monotonos": aabb_en_mono, "AABB_reales_total": int(real[:, 0].sum()),
                  "AABB_sentido (primer par mayor = desc)": dir_aabb,
                  "excluyendo_tramos_monotonos": bloque(S_grp, None, range(18, 24)),
                  "asimetria_excluyendo_monotonos": asim(S_grp, None, 18)}

res["6_color"] = {"patron_de_color_de_ventanas_reales": col_pat,
                  "nulo_dentro_de_grupo_x_color": bloque(S_col), "asimetria_grupo_x_color": asim(S_col)}

sites = {}
for i, (f, g) in enumerate(fichas):
    sites.setdefault(proc.get(f.qu) or "sin procedencia", []).append(i)
c7 = []
for k, idx in sorted(sites.items(), key=lambda kv: -real[kv[1], :3].sum()):
    idx = np.array(idx)
    if real[idx, :3].sum() == 0:
        continue
    b = bloque(S_grp, idx, range(3))
    c7.append({"procedencia": k, "fichas": int(len(idx)), **{m: [b[m]["real"], b[m]["azar"], b[m]["p_sup"]] for m in MOT[:3]},
               "asimetria_p_sup": asim(S_grp, idx)["AABB+ABAB-2ABBA"]["p_sup"]})
res["7_procedencia (real, azar, p_sup)"] = c7[:14]
res["7_n_procedencias_con_motivos"] = len(c7)
sig = [r["procedencia"] for r in c7 if r["fichas"] >= 3 and r["asimetria_p_sup"] <= 0.05]
res["7_procedencias_con_asimetria_p<=0.05 (>=3 fichas)"] = sig

# 8. extras
best = {}
for i, (f, g) in enumerate(fichas):
    if f.qu not in best or f.n_known > fichas[best[f.qu]][0].n_known:
        best[f.qu] = i
uno = np.array(sorted(best.values()))
z_abba = (S_grp[:, :, 2] == 0)
prof = ((S_grp[:, :, 0] > 0) & (S_grp[:, :, 1] > 0) & z_abba).sum(0)
prof2 = ((S_grp[:, :, 0] > 0) & (S_grp[:, :, 1] > 0)).sum(0)
res["8_extras"] = {
    "quipus_distintos": int(len(best)), "fichas_duplicadas_de_un_mismo_qu": int(F - len(best)),
    "una_ficha_por_quipu": bloque(S_grp, uno, range(3)), "una_ficha_por_quipu_asimetria": asim(S_grp, uno),
    "fichas_sin_ningun_ABBA": resumen(z_abba[:, 0].sum(), z_abba[:, 1:].sum(0)),
    "fichas_perfil_Huanuco (>=1 AABB, >=1 ABAB, 0 ABBA)": resumen(prof[0], prof[1:]),
    "fichas_con_AABB_y_ABAB": resumen(prof2[0], prof2[1:]),
    "valor_maximo_mediano_por_motivo": {m: (float(np.median(x)) if x else None) for m, x in vmax.items()},
    "cuota_ventanas_con_max<=9": {m: (round(float(np.mean(np.array(x) <= 9)), 3) if x else None) for m, x in vmax.items()},
    "p_bilateral_ABBA_aprox": float(min(1.0, 2 * min(res["1_reproduccion"]["dentro_del_grupo_uid"]["ABBA"]["p_inf"],
                                                      res["1_reproduccion"]["dentro_del_grupo_uid"]["ABBA"]["p_sup"]))),
    "bonferroni_6_motivos_umbral": round(0.05 / 6, 4)}
res["segundos"] = {"bucle": round(t_loop, 1), "total": round(time.time() - T0, 1)}
pathlib.Path(a.out).parent.mkdir(parents=True, exist_ok=True)
json.dump(res, open(a.out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps(res, ensure_ascii=False, indent=1))
