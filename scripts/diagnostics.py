"""Auditoría de cordura (solo agregados): ¿el orden observado es informativo? ¿grupos contiguos?
uso: python -I scripts/diagnostics.py DB SPLIT.json discovery
"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))
import numpy as np  # noqa: E402
from quipu.data import load_fichas  # noqa: E402
from quipu.nulls import permute  # noqa: E402
from quipu.relations_f2 import groups_of  # noqa: E402

db, split, part = sys.argv[1:4]
fams = set(json.load(open(split))[part])
F = [f for f in load_fichas(db) if f.particion in fams and f.n_known >= 5]
rng = np.random.default_rng(5)


def adj_stats(V):
    a, b = V[:, :-1], V[:, 1:]
    ok = np.isfinite(a) & np.isfinite(b)
    eq = ((a == b) & ok).sum(axis=1)
    with np.errstate(divide="ignore", invalid="ignore"):
        d = np.where(ok, np.abs(np.log10(a) - np.log10(b)), 0).sum(axis=1) / np.maximum(ok.sum(axis=1), 1)
    return eq, d


eq_o = eq_n = 0
d_o, d_n, p_eq = [], [], []
for f in F:
    e, d = adj_stats(f.valor[None, :])
    V = permute(f.valor, 199, rng)
    E, D = adj_stats(V)
    eq_o += e[0]; eq_n += E.mean(); d_o.append(d[0]); d_n.append(D.mean())
    p_eq.append(((E >= e[0]).sum() + 1) / 200)
print(f"pares adyacentes iguales: obs={eq_o} nulo={eq_n:.1f} razon={eq_o / eq_n:.2f}")
print(f"|dif log10| adyacente medio: obs={np.mean(d_o):.3f} nulo={np.mean(d_n):.3f}")
print(f"fichas con p<0.05 en igualdad adyacente: {sum(p < 0.05 for p in p_eq)}/{len(F)}")

# contigüidad de grupos
cont = tot = 0
gsz = []
for f in F:
    for idx in groups_of(f.grupo):
        tot += 1; gsz.append(len(idx))
        cont += int(idx[-1] - idx[0] + 1 == len(idx))
print(f"grupos contiguos en el orden usado: {cont}/{tot}; tamaño mediana={np.median(gsz)}, p90={np.percentile(gsz, 90)}, >12: {sum(s > 12 for s in gsz)}")
# posiciones: monotonía con posicion_cm no disponible aquí; huecos
gaps = sum(int((np.diff(f.posicion) != 1).sum()) for f in F)
print(f"saltos de ordinal != 1 dentro de fichas: {gaps}")
