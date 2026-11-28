import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))
import numpy as np
from quipu.color import a1_masks, a1_counts, a1_reference, a2_counts
from quipu.f3 import group_totals, match_counts, m_reference, x_values
from quipu.relations_f2 import groups_of
from quipu.nulls import permute


def test_a1_basic():
    v = np.array([2., 3., 5., 7.])
    c = np.array(["W", "W", "R", "B"])
    C, R = a1_counts(v[None, :], a1_masks(c))
    # relación 5 = 2+3 (bloque W,W homogéneo -> acoplada)
    assert (int(C[0]), int(R[0])) == (1, 1)


def test_a1_equals_reference():
    rng = np.random.default_rng(0)
    for _ in range(200):
        n = rng.integers(4, 25)
        v = rng.integers(0, 6, n).astype(float)
        v[rng.random(n) < 0.15] = np.nan
        c = rng.choice(["", "W", "R", "B"], n, p=[.15, .4, .3, .15])
        C, R = a1_counts(v[None, :], a1_masks(c))
        assert (int(C[0]), int(R[0])) == a1_reference(v, c)


def test_a2_counts_observed():
    c = np.array(["W", "W", "R", "R", "B"])
    g = np.array(["a", "a", "b", "b", "c"])
    r = a2_counts(c, g, 0, None)[0]
    assert r.tolist() == [2, 2, 0, 2]   # dos límites, ambos con cambio; dentro: 2 pares sin cambio


def test_f3_equals_reference():
    rng = np.random.default_rng(1)
    for _ in range(100):
        ny = rng.integers(4, 30)
        y = rng.integers(0, 30, ny).astype(float); y[rng.random(ny) < 0.1] = np.nan
        grp = np.array([f"g{k // 3}" for k in range(ny)])
        gs = groups_of(grp)
        x = rng.integers(0, 60, rng.integers(1, 20)).astype(float)
        xv = x_values(x)
        T = group_totals(y[None, :], gs)
        got = match_counts(T, xv, np.zeros(len(xv), int), 1)[0, 0]
        assert got == m_reference(x, y, gs)


def test_f3_replicas_match_reference():
    rng = np.random.default_rng(2)
    y = rng.integers(1, 20, 18).astype(float)
    gs = groups_of(np.array([f"g{k // 3}" for k in range(18)]))
    Y = permute(y, 7, rng)
    x = rng.integers(10, 60, 15).astype(float); xv = x_values(x)
    M = match_counts(group_totals(Y, gs), xv, np.zeros(len(xv), int), 1)[:, 0]
    assert M.tolist() == [m_reference(x, Y[b], gs) for b in range(7)]
