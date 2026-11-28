"""Modelos nulos. Todos conservan exactamente qué posiciones tienen valor ausente (NaN)
y el multiconjunto de valores conocidos dentro del ámbito permutado.

N1: permutación de valores conocidos dentro de la ficha.
N2: permutación de valores conocidos dentro de cada grupo resuelto (conserva magnitudes por grupo);
    las cuerdas sin grupo se permutan entre sí.
"""
from __future__ import annotations
import numpy as np


def permute(v: np.ndarray, B: int, rng: np.random.Generator, blocks: np.ndarray | None = None) -> np.ndarray:
    v = np.asarray(v, dtype=float)
    V = np.tile(v, (B, 1))
    labels = np.zeros(len(v), dtype=int) if blocks is None else np.asarray(blocks)
    for lab in np.unique(labels):
        idx = np.where((labels == lab) & np.isfinite(v))[0]
        if len(idx) < 2:
            continue
        V[:, idx] = rng.permuted(np.tile(v[idx], (B, 1)), axis=1)
    return V
