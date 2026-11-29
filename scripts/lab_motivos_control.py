"""Control posterior de v10: ¿los motivos del modelo resisten un barajado DENTRO de cada grupo, y son especiales
frente a motivos señuelo que el modelo no tiene? Solo agregados.
uso: python -I scripts/lab_motivos_control.py DB OUT.json [--B 999] [--seed 20261201]
"""
import argparse, json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))
import numpy as np  # noqa: E402
from quipu.data import load_fichas  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("db"); ap.add_argument("out")
ap.add_argument("--B", type=int, default=999); ap.add_argument("--seed", type=int, default=20261201)
a = ap.parse_args()
rng = np.random.default_rng(a.seed)
NAMES = ["AABB", "ABAB", "CAB (A b b b)", "señuelo ABBA", "señuelo b b b A", "señuelo AAAA"]


def windows(g):
    if len(g) < 4:
        return np.zeros(0, int)
    ok = (g[:-3] != "") & (g[:-3] == g[1:-2]) & (g[:-3] == g[2:-1]) & (g[:-3] == g[3:])
    return np.where(ok)[0]


def count(V, w):
    if len(w) == 0:
        return np.zeros((len(V), 6))
    v1, v2, v3, v4 = V[:, w], V[:, w + 1], V[:, w + 2], V[:, w + 3]
    ok = (v1 > 0) & (v2 > 0) & (v3 > 0) & (v4 > 0)
    m = [ok & (v1 == v2) & (v3 == v4) & (v1 != v3), ok & (v1 == v3) & (v2 == v4) & (v1 != v2),
         ok & (v1 > v2) & (v2 == v3) & (v3 == v4), ok & (v1 == v4) & (v2 == v3) & (v1 != v2),
         ok & (v4 > v3) & (v1 == v2) & (v2 == v3), ok & (v1 == v2) & (v2 == v3) & (v3 == v4)]
    return np.stack([x.sum(1) for x in m], 1).astype(float)


def perm_within(g, B):
    """Permutaciones de índices que solo mueven cuerdas dentro de su grupo (las sin grupo quedan fijas)."""
    n = len(g)
    key = np.unique(g, return_inverse=True)[1].astype(float)
    key[g == ""] = -1 - np.arange(n)[g == ""]  # cada cuerda sin grupo es su propio bloque
    r = rng.random((B, n))
    order0 = np.argsort(key, kind="stable")
    sk = key[order0]
    out = np.empty((B, n), int)
    idx = np.lexsort((r, np.broadcast_to(key, (B, n))), axis=1)  # ordena por grupo y, dentro, al azar
    out[:, order0] = idx  # la posición k-ésima del grupo recibe una cuerda al azar del mismo grupo
    assert (key[out] == key[None, :]).all() and (sk == np.sort(key)).all()
    return out


AGG_W = np.zeros((a.B + 1, 6)); AGG_F = np.zeros((a.B + 1, 6)); m = 0
for f in load_fichas(a.db):
    g = np.asarray(f.grupo.tolist())
    if f.n_known < 10 or len(set(g.tolist()) - {""}) < 2:
        continue
    w = windows(g); m += 1
    pw = perm_within(g, a.B)
    AGG_W += count(np.vstack([f.valor[None, :], f.valor[pw]]), w)
    pf = np.argsort(rng.random((a.B, f.n)), axis=1)
    AGG_F += count(np.vstack([f.valor[None, :], f.valor[pf]]), w)
res = {"fichas": m, "B": a.B, "seed": a.seed}
for tag, M in (("dentro_del_grupo", AGG_W), ("toda_la_ficha", AGG_F)):
    res[tag] = {NAMES[j]: {"real": float(M[0, j]), "azar": round(float(M[1:, j].mean()), 1),
                           "razon": round(float(M[0, j] / max(M[1:, j].mean(), 1e-9)), 2),
                           "p": float(((M[1:, j] >= M[0, j]).sum() + 1) / (a.B + 1))} for j in range(6)}
pathlib.Path(a.out).parent.mkdir(parents=True, exist_ok=True)
json.dump(res, open(a.out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for tag in ("toda_la_ficha", "dentro_del_grupo"):
    print("---", tag)
    for k, v in res[tag].items():
        print(f"{k:18s} real {v['real']:6.0f}  azar {v['azar']:7.1f}  x{v['razon']:<5}  p {v['p']}")
