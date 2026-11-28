"""Familia F2 (pre-registrada en PROTOCOL v2): relaciones entre grupos resueltos (grupo_uid).

F2a 'cuerda total de grupo': cuerda i (fuera del grupo G) con v[i] == suma(G), |G| >= 2, todo G conocido.
F2b 'grupo suma cuerda a cuerda': grupo A (|A| = m >= 2) con A_j == B_j + C_j para todo j,
     siendo B, C otros dos grupos distintos de tamaño m (B != C), todos conocidos.
Ambas se evalúan vectorizadas sobre B réplicas.
"""
from __future__ import annotations
import numpy as np

_P = np.int64(2_147_483_647)


def groups_of(grupo: np.ndarray) -> list[np.ndarray]:
    out = []
    for g in dict.fromkeys(grupo.tolist()):
        if g == "":
            continue
        idx = np.where(grupo == g)[0]
        if len(idx) >= 2:
            out.append(idx)
    return out


def f2a_count(V: np.ndarray, groups: list[np.ndarray]) -> np.ndarray:
    """(B,) número de cuerdas que igualan el total de otro grupo (al que no pertenecen)."""
    V = np.atleast_2d(V)
    Bn, n = V.shape
    if not groups:
        return np.zeros(Bn, dtype=np.int32)
    G = np.stack([np.where((V[:, idx] > 0).sum(axis=1) >= 2, V[:, idx].sum(axis=1), np.nan) for idx in groups], axis=1)  # v3: >=2 no nulos
    member = np.zeros((len(groups), n), bool)
    for k, idx in enumerate(groups):
        member[k, idx] = True
    hit = np.zeros((Bn, n), bool)
    for k in range(len(groups)):
        with np.errstate(invalid="ignore"):
            eq = (V == G[:, [k]]) & ~member[k][None, :]
        hit |= eq
    return hit.sum(axis=1).astype(np.int32)


def f2b_count(V: np.ndarray, groups: list[np.ndarray], seed: int = 99) -> np.ndarray:
    """(B,) número de grupos A que son suma cuerda a cuerda de otros dos grupos de igual tamaño.
    Usa hash lineal mod p (h(B+C) = h(B)+h(C)); la colisión es despreciable y afecta igual a reales y nulos."""
    V = np.atleast_2d(V)
    Bn = V.shape[0]
    out = np.zeros(Bn, dtype=np.int32)
    by_size: dict[int, list[np.ndarray]] = {}
    for idx in groups:
        by_size.setdefault(len(idx), []).append(idx)
    rng = np.random.default_rng(seed)
    for m, gs in by_size.items():
        if len(gs) < 3:
            continue
        r = rng.integers(1, int(_P) - 1, m).astype(np.int64)
        M = np.stack([V[:, idx] for idx in gs], axis=1)                       # (B, g, m)
        ok = np.isfinite(M).all(axis=2) & (np.nan_to_num(M).sum(axis=2) > 0)      # (B, g); v3: grupo no todo cero
        X = np.where(np.isfinite(M), M, 0).astype(np.int64) % _P
        H = (X * r[None, None, :] % _P).sum(axis=2) % _P                       # (B, g)
        g = len(gs)
        bi, ci = np.triu_indices(g, k=1)
        S = (H[:, bi] + H[:, ci]) % _P                                         # (B, pairs)
        okp = ok[:, bi] & ok[:, ci]
        for a in range(g):
            valid = okp & (bi != a)[None, :] & (ci != a)[None, :]
            found = ((S == H[:, [a]]) & valid).any(axis=1) & ok[:, a]
            out += found.astype(np.int32)
    return out


def f2b_reference(v: np.ndarray, groups: list[np.ndarray]) -> int:
    """Referencia exacta ingenua para pruebas."""
    cnt = 0
    for a, A in enumerate(groups):
        va = v[A]
        if not np.isfinite(va).all() or va.sum() <= 0:
            continue
        found = False
        for b, Bi in enumerate(groups):
            for c, Ci in enumerate(groups):
                if found or b >= c or a in (b, c) or len(Bi) != len(A) or len(Ci) != len(A):
                    continue
                vb, vc = v[Bi], v[Ci]
                if np.isfinite(vb).all() and np.isfinite(vc).all() and vb.sum() > 0 and vc.sum() > 0 and (va == vb + vc).all():
                    found = True
        cnt += found
    return cnt


def f2a_reference(v: np.ndarray, groups: list[np.ndarray]) -> int:
    hit = set()
    for idx in groups:
        if not np.isfinite(v[idx]).all() or (v[idx] > 0).sum() < 2:
            continue
        t = v[idx].sum()
        for i in range(len(v)):
            if i not in set(idx.tolist()) and v[i] == t:
                hit.add(i)
    return len(hit)
