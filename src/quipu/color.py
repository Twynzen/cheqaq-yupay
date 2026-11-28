"""A1 y A2 (PROTOCOL v5): acoplamiento entre color y aritmética / color y grupo.

A1: entre las relaciones F1 (i, lado, L), fracción 'acoplada al color':
    (a) bloque sumado homogéneo en color, o (b) el color de la cuerda suma no aparece en el bloque.
    Solo cuentan relaciones con todos los colores conocidos. Nulo N1 sobre valores, colores fijos.
A2: D = P(cambio de color | límite de grupo) - P(cambio de color | dentro de grupo).
    Nulo: desplazamiento circular de la secuencia de etiquetas de grupo (colores fijos).
"""
from __future__ import annotations
import numpy as np
from .relations import _windows


def a1_masks(color: np.ndarray, lmax: int = 12):
    """Para cada L: (eval_prev, coup_prev, eval_next, coup_next), arreglos bool (n,). Solo depende del color."""
    c = np.asarray(color)
    n = len(c)
    out = {}
    for L in range(2, min(lmax, n - 1) + 1):
        ep = np.zeros(n, bool); cp = np.zeros(n, bool)
        en = np.zeros(n, bool); cn = np.zeros(n, bool)
        for i in range(n):
            if c[i] == "":
                continue
            for side, blk in (("p", range(i - L, i)), ("n", range(i + 1, i + 1 + L))):
                if blk.start < 0 or blk.stop > n:
                    continue
                bc = c[blk.start:blk.stop]
                if (bc == "").any():
                    continue
                coupled = len(set(bc.tolist())) == 1 or c[i] not in set(bc.tolist())
                if side == "p":
                    ep[i] = True; cp[i] = coupled
                else:
                    en[i] = True; cn[i] = coupled
        out[L] = (ep, cp, en, cn)
    return out


def a1_counts(V: np.ndarray, masks, tol: float = 0.0):
    """V (B, n). Devuelve (C, R) de forma (B,): relaciones acopladas y evaluables."""
    V = np.atleast_2d(np.asarray(V, dtype=float))
    Bn = V.shape[0]
    C = np.zeros(Bn, dtype=np.int64); R = np.zeros(Bn, dtype=np.int64)
    known = np.isfinite(V)
    for L, (ep, cp, en, cn) in masks.items():
        sp, vp, sn, vn = _windows(V, L)
        with np.errstate(invalid="ignore"):
            hp = known & vp & (np.abs(V - sp) <= tol)
            hn = known & vn & (np.abs(V - sn) <= tol)
        R += (hp & ep).sum(1) + (hn & en).sum(1)
        C += (hp & cp).sum(1) + (hn & cn).sum(1)
    return C, R


def a1_reference(v, color, lmax=12, tol=0.0):
    """Referencia ingenua para pruebas."""
    n = len(v); C = R = 0
    for i in range(n):
        if not np.isfinite(v[i]) or color[i] == "":
            continue
        for L in range(2, lmax + 1):
            for blk in (list(range(i - L, i)), list(range(i + 1, i + 1 + L))):
                if blk[0] < 0 or blk[-1] >= n:
                    continue
                w = [v[k] for k in blk]
                if not all(np.isfinite(w)) or sum(x > 0 for x in w) < 2 or abs(v[i] - sum(w)) > tol:
                    continue
                bc = [color[k] for k in blk]
                if "" in bc:
                    continue
                R += 1
                C += int(len(set(bc)) == 1 or color[i] not in bc)
    return C, R


def a2_pairs(color: np.ndarray, grupo: np.ndarray):
    """Índices de cuerdas con grupo resuelto, en orden; pares adyacentes en esa subsecuencia."""
    idx = np.where(np.asarray(grupo) != "")[0]
    return idx


def a2_counts(color: np.ndarray, grupo: np.ndarray, B: int, rng: np.random.Generator | None):
    """Devuelve arrays (B+1, 4): [cambios en límite, límites, cambios dentro, dentro]; fila 0 = observado."""
    idx = a2_pairs(color, grupo)
    c = np.asarray(color)[idx]; g = np.asarray(grupo)[idx]
    m = len(idx)
    if m < 3 or len(set(g.tolist())) < 2:
        return None
    _, gcode = np.unique(g, return_inverse=True)
    ok = (c[:-1] != "") & (c[1:] != "")
    change = (c[:-1] != c[1:]) & ok
    shifts = np.zeros(B + 1, dtype=int)
    if B:
        shifts[1:] = rng.integers(1, m, B)
    G = np.stack([np.roll(gcode, s) for s in shifts])   # (B+1, m)
    bnd = (G[:, :-1] != G[:, 1:]) & ok[None, :]
    wit = (G[:, :-1] == G[:, 1:]) & ok[None, :]
    return np.stack([(bnd & change).sum(1), bnd.sum(1), (wit & change).sum(1), wit.sum(1)], axis=1)
