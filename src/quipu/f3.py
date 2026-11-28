"""F3 (PROTOCOL v5): relaciones entre khipus del mismo sitio.

M(X, Y) = nº de cuerdas de X (valor conocido >= 11) cuyo valor iguala el total de un grupo resuelto
y completo de Y (|G| >= 2, >= 2 valores no nulos, total >= 11). Nulo: N1 sobre Y (X fijo).
"""
from __future__ import annotations
import numpy as np
from .relations_f2 import groups_of

MINV = 11.0


def x_values(v: np.ndarray) -> np.ndarray:
    v = np.asarray(v, dtype=float)
    return v[np.isfinite(v) & (v >= MINV)]


def group_totals(V: np.ndarray, groups) -> np.ndarray:
    """V (B, n) -> (B, G) totales válidos, NaN si el grupo no cumple."""
    V = np.atleast_2d(V)
    if not groups:
        return np.full((V.shape[0], 0), np.nan)
    cols = []
    for idx in groups:
        S = V[:, idx]
        tot = S.sum(1)  # NaN si algún valor desconocido
        ok = np.isfinite(tot) & ((S > 0).sum(1) >= 2) & (tot >= MINV)
        cols.append(np.where(ok, tot, np.nan))
    return np.stack(cols, axis=1)


def match_counts(T: np.ndarray, xs: np.ndarray, pair_id: np.ndarray, npairs: int) -> np.ndarray:
    """T (B, G) totales (NaN = inválido); xs (M,) valores de X concatenados; pair_id (M,).
    Devuelve (B, npairs): nº de x que aparecen entre los totales de cada réplica."""
    Bn = T.shape[0]
    out = np.zeros((Bn, npairs), dtype=np.int64)
    if T.shape[1] == 0 or len(xs) == 0:
        return out
    big = float(max(np.nanmax(np.where(np.isfinite(T), T, 0)), xs.max()) + 1) * 2
    Tf = np.where(np.isfinite(T), T, -1.0) + np.arange(Bn)[:, None] * big   # inválidos nunca coinciden (x >= 11)
    flat = np.sort(Tf.ravel())
    q = xs[None, :] + np.arange(Bn)[:, None] * big                           # (B, M)
    pos = np.searchsorted(flat, q.ravel()).clip(0, len(flat) - 1)
    hit = (flat[pos] == q.ravel()).reshape(Bn, -1)
    for b in range(Bn):
        out[b] = np.bincount(pair_id, weights=hit[b], minlength=npairs).astype(np.int64)
    return out


def m_reference(x_vals, y_vals, y_groups) -> int:
    """Referencia ingenua de M(X, Y)."""
    tots = set()
    for idx in y_groups:
        w = [y_vals[k] for k in idx]
        if all(np.isfinite(w)) and sum(a > 0 for a in w) >= 2 and sum(w) >= MINV:
            tots.add(sum(w))
    return sum(1 for a in x_vals if np.isfinite(a) and a >= MINV and a in tots)


__all__ = ["x_values", "group_totals", "match_counts", "m_reference", "groups_of"]
