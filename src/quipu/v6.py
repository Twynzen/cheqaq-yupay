"""Pruebas v6 (PROTOCOL v6): P1, C1, C2, T1, R1. Todas devuelven conteos agregables entre fichas."""
from __future__ import annotations
import numpy as np


def ordered_groups(grupo: np.ndarray) -> list[np.ndarray]:
    """Grupos resueltos en orden de aparición (índices), tamaño >= 2."""
    out = []
    g = np.asarray(grupo)
    for lab in dict.fromkeys(g.tolist()):
        if lab == "":
            continue
        idx = np.where(g == lab)[0]
        if len(idx) >= 2:
            out.append(idx)
    return out


# ---------- P1 ----------
def p1_groups(v: np.ndarray, groups) -> list[tuple[int, int]]:
    """Lista (m, pos) de grupos completos m>=3 con una cuerda = suma de las demás (>=2 demás no nulas)."""
    out = []
    for idx in groups:
        w = np.asarray(v, float)[idx]
        m = len(w)
        if m < 3 or not np.isfinite(w).all():
            continue
        tot = w.sum()
        for j in range(m):
            if 2 * w[j] == tot and ((w > 0).sum() - (w[j] > 0)) >= 2:
                out.append((m, j))
                break
    return out


# ---------- C1 ----------
def c1_pairs(color: np.ndarray, groups):
    """Pares de grupos consecutivos, mismo tamaño, colores conocidos, >=2 colores en el primero."""
    c = np.asarray(color)
    out = []
    for a, b in zip(groups[:-1], groups[1:]):
        if len(a) != len(b):
            continue
        ca, cb = c[a], c[b]
        if (ca == "").any() or (cb == "").any() or len(set(ca.tolist())) < 2:
            continue
        out.append((a, b))
    return out


def c1_counts(color: np.ndarray, groups, B: int, rng) -> np.ndarray | None:
    """(B+1,) nº de pares con secuencia idéntica; fila 0 observada; nulo: permutar colores dentro de cada grupo."""
    pairs = c1_pairs(color, groups)
    if not pairs:
        return None
    _, code = np.unique(np.asarray(color), return_inverse=True)
    C = np.tile(code, (B + 1, 1))
    for idx in groups:
        if B:
            C[1:, idx] = rng.permuted(C[1:, idx], axis=1)
    out = np.zeros(B + 1, np.int64)
    for a, b in pairs:
        out += (C[:, a] == C[:, b]).all(axis=1)
    return out, len(pairs)


# ---------- C2 ----------
def _ss(y: np.ndarray, C: np.ndarray, k: int):
    """y (n,), C (R, n) códigos 0..k-1. Devuelve SSB (R,) y SST (escalar)."""
    R, n = C.shape
    sst = float(((y - y.mean()) ** 2).sum())
    rows = np.repeat(np.arange(R), n)
    flat = rows * k + C.ravel()
    s = np.bincount(flat, weights=np.tile(y, R), minlength=R * k).reshape(R, k)
    c = np.bincount(flat, minlength=R * k).reshape(R, k)
    with np.errstate(invalid="ignore", divide="ignore"):
        ssb = np.where(c > 0, s * s / np.maximum(c, 1), 0).sum(1) - n * y.mean() ** 2
    return ssb, sst


def c2_counts(v, color, grupo, B, rng, mode="shift"):
    """Devuelve (SSB (B+1,), SST (B+1,)) de log(1+valor) por color; fila 0 observada.
    mode 'shift': desplazamiento circular del color sobre toda la ficha (se evalúa donde valor y color-réplica son conocidos).
    mode 'within': permutación del color dentro de cada grupo resuelto, entre cuerdas con valor y color conocidos."""
    v = np.asarray(v, float); c = np.asarray(color); g = np.asarray(grupo)
    if mode == "shift":
        n = len(v)
        if n < 5:
            return None
        labs, code = np.unique(c, return_inverse=True)
        unk = int(np.where(labs == "")[0][0]) if (labs == "").any() else -1
        k = len(labs)
        sh = np.concatenate([[0], rng.integers(1, n, B)])
        ssb = np.zeros(B + 1); sst = np.zeros(B + 1)
        known = np.isfinite(v)
        for r in range(B + 1):
            cr = np.roll(code, sh[r])
            m = known & (cr != unk)
            if m.sum() < 5:
                continue
            bb, tt = _ss(np.log1p(v[m]), cr[m][None, :], k)
            ssb[r] = bb[0]; sst[r] = tt
        if sst[0] == 0 or len(set(code[known & (code != unk)].tolist())) < 2:
            return None
        return ssb, sst
    keep = np.isfinite(v) & (c != "") & (g != "")
    if keep.sum() < 5 or len(set(c[keep].tolist())) < 2:
        return None
    y = np.log1p(v[keep]); gk = g[keep]
    _, code = np.unique(c[keep], return_inverse=True)
    C = np.tile(code, (B + 1, 1))
    for lab in np.unique(gk):
        idx = np.where(gk == lab)[0]
        if len(idx) >= 2 and B:
            C[1:, idx] = rng.permuted(C[1:, idx], axis=1)
    ssb, sst = _ss(y, C, int(code.max()) + 1)
    return ssb, np.full(B + 1, sst)


# ---------- T1 ----------
def t1_pairs(v, groups):
    v = np.asarray(v, float)
    out = []
    for a, b in zip(groups[:-1], groups[1:]):
        if len(a) != len(b) or len(a) < 3:
            continue
        if np.isfinite(v[a]).all() and np.isfinite(v[b]).all():
            out.append((a, b))
    return out


def t1_stat(V: np.ndarray, pairs):
    """V (R, n). Devuelve (suma de r, nº de pares válidos) por réplica."""
    V = np.atleast_2d(V)
    S = np.zeros(V.shape[0]); N = np.zeros(V.shape[0])
    for a, b in pairs:
        A = np.log1p(V[:, a]); Bm = np.log1p(V[:, b])
        A = A - A.mean(1, keepdims=True); Bm = Bm - Bm.mean(1, keepdims=True)
        den = np.sqrt((A * A).sum(1) * (Bm * Bm).sum(1))
        ok = den > 0
        r = np.where(ok, (A * Bm).sum(1) / np.where(ok, den, 1), 0)
        S += r; N += ok
    return S, N


# ---------- R1 ----------
def r1_counts(v):
    v = np.asarray(v, float)
    w = v[np.isfinite(v) & (v >= 20)]
    return int((w % 10 == 0).sum()), len(w), np.bincount((w % 10).astype(int), minlength=10)
