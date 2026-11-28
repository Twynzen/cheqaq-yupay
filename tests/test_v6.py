import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))
import numpy as np
from quipu.v6 import ordered_groups, p1_groups, c1_counts, c2_counts, t1_pairs, t1_stat, r1_counts


def test_p1():
    v = np.array([10., 3., 7., 1., 2., 4., 5., 9., 4.])
    g = np.array(["a"] * 3 + ["b"] * 3 + ["c"] * 3)
    # a: 10 = 3+7 en posición 0; b: sin suma; c: 9 = 5+4 en posición 1
    assert p1_groups(v, ordered_groups(g)) == [(3, 0), (3, 1)]


def test_p1_excluye_trivial():
    v = np.array([5., 5., 0.]); g = np.array(["a"] * 3)
    assert p1_groups(v, ordered_groups(g)) == []


def test_c1():
    c = np.array(["W", "R", "W", "R", "R", "W"]); g = np.array(["a", "a", "b", "b", "c", "c"])
    out, n = c1_counts(c, ordered_groups(g), 0, None)
    assert n == 2 and out[0] == 1


def test_c2_within_perfecto():
    v = np.array([1., 100., 1., 100., 1., 100.]); c = np.array(["W", "R"] * 3); g = np.array(["a"] * 6)
    ssb, sst = c2_counts(v, c, g, 50, np.random.default_rng(0), "within")
    assert abs(ssb[0] / sst[0] - 1) < 1e-9 and (ssb[1:] <= ssb[0] + 1e-9).all()


def test_c2_shift_obs_igual_within_obs():
    rng = np.random.default_rng(3)
    v = rng.integers(1, 50, 30).astype(float); c = rng.choice(["W", "R", "B"], 30); g = np.array(["a"] * 30)
    a = c2_counts(v, c, g, 5, rng, "shift"); b = c2_counts(v, c, g, 5, rng, "within")
    assert abs(a[0][0] - b[0][0]) < 1e-8 and abs(a[1][0] - b[1][0]) < 1e-8


def test_t1():
    v = np.array([1., 5., 20., 2., 9., 50.]); g = np.array(["a"] * 3 + ["b"] * 3)
    S, N = t1_stat(v[None, :], t1_pairs(v, ordered_groups(g)))
    assert N[0] == 1 and S[0] > 0.95


def test_r1():
    k, n, d = r1_counts(np.array([20., 25., 30., 7., np.nan, 41.]))
    assert (k, n) == (2, 4) and d[0] == 2 and d[5] == 1 and d[1] == 1
