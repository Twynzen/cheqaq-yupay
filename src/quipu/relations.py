"""Familia F1 (pre-registrada): cuerda suma adyacente.

Una cuerda i es 'cuerda suma' si v[i] == suma de un bloque contiguo de L cuerdas (2 <= L <= lmax)
inmediatamente antes (i-L..i-1) o inmediatamente después (i+1..i+L), dentro de la misma ficha,
con todos los valores completos (sin NaN). Tolerancia absoluta `tol` (0 = exacta, análisis principal).
"""
from __future__ import annotations
import numpy as np


def _windows(V: np.ndarray, L: int):
    """V: (B, n) con NaN. Devuelve (sum_prev, valid_prev, sum_next, valid_next), cada uno (B, n)."""
    B, n = V.shape
    known = np.isfinite(V)
    X = np.where(known, V, 0.0)
    P = np.zeros((B, n + 1))
    P[:, 1:] = np.cumsum(X, axis=1)
    K = np.zeros((B, n + 1), dtype=np.int32)
    K[:, 1:] = np.cumsum(known, axis=1)
    Z = np.zeros((B, n + 1), dtype=np.int32)
    Z[:, 1:] = np.cumsum(known & (X > 0), axis=1)  # v3: al menos 2 sumandos no nulos
    sp = np.full((B, n), np.nan)
    vp = np.zeros((B, n), bool)
    sn = np.full((B, n), np.nan)
    vn = np.zeros((B, n), bool)
    if n > L:
        i = np.arange(L, n)  # bloque previo i-L .. i-1
        sp[:, i] = P[:, i] - P[:, i - L]
        vp[:, i] = ((K[:, i] - K[:, i - L]) == L) & ((Z[:, i] - Z[:, i - L]) >= 2)
        j = np.arange(0, n - L)  # bloque siguiente j+1 .. j+L
        sn[:, j] = P[:, j + L + 1] - P[:, j + 1]
        vn[:, j] = ((K[:, j + L + 1] - K[:, j + 1]) == L) & ((Z[:, j + L + 1] - Z[:, j + 1]) >= 2)
    return sp, vp, sn, vn


def sum_cord_matrix(V: np.ndarray, lmax: int = 12, tol: float = 0.0, lmin: int = 2, minval: float = 0.0) -> np.ndarray:
    """(B, n) bool: la cuerda i es cuerda suma (F1) en la réplica b."""
    V = np.atleast_2d(np.asarray(V, dtype=float))
    known = np.isfinite(V)
    known = known & (np.nan_to_num(V) >= minval)
    hit = np.zeros(V.shape, bool)
    n = V.shape[1]
    for L in range(lmin, min(lmax, n - 1) + 1):
        sp, vp, sn, vn = _windows(V, L)
        with np.errstate(invalid="ignore"):
            hit |= known & vp & (np.abs(V - sp) <= tol)
            hit |= known & vn & (np.abs(V - sn) <= tol)
    return hit


def sum_cord_detail(v: np.ndarray, lmax: int = 12, tol: float = 0.0):
    """Lista de relaciones (i, lado, L) de una ficha observada (para reportes y análisis de color)."""
    v = np.asarray(v, dtype=float)
    out = []
    for L in range(2, lmax + 1):
        sp, vp, sn, vn = _windows(v[None, :], L)
        for i in range(len(v)):
            if not np.isfinite(v[i]):
                continue
            if vp[0, i] and abs(v[i] - sp[0, i]) <= tol:
                out.append((i, "prev", L))
            if vn[0, i] and abs(v[i] - sn[0, i]) <= tol:
                out.append((i, "next", L))
    return out


def sum_cords_reference(v, lmax=12, tol=0.0, lmin=2, minval=0.0):
    """Implementación ingenua de referencia (para pruebas de equivalencia)."""
    n = len(v)
    res = np.zeros(n, bool)
    for i in range(n):
        if not np.isfinite(v[i]) or v[i] < minval:
            continue
        for L in range(lmin, lmax + 1):
            for idx in (list(range(i - L, i)), list(range(i + 1, i + 1 + L))):
                if idx[0] < 0 or idx[-1] >= n:
                    continue
                w = [v[k] for k in idx]
                if all(np.isfinite(w)) and sum(x > 0 for x in w) >= 2 and abs(v[i] - sum(w)) <= tol:
                    res[i] = True
    return res


def kfg_sequence(v: np.ndarray) -> np.ndarray:
    """Réplica de la convención KFG: se eliminan las cuerdas de valor 0 (las ventanas las saltan).
    Los NaN restantes (valores no derivables) siguen rompiendo ventanas."""
    v = np.asarray(v, dtype=float)
    return v[~(v == 0)]


def kfg_pp_matrix(V: np.ndarray) -> np.ndarray:
    """Suma colgante-colgante tipo Khipu Field Guide sobre la secuencia ya comprimida:
    >=3 sumandos contiguos no nulos, valor suma >=11, ventana <=250, coincidencia exacta."""
    return sum_cord_matrix(V, lmax=250, tol=0.0, lmin=3, minval=11)
