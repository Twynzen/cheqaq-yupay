import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))
import numpy as np  # noqa: E402
from quipu.relations_f2 import groups_of, f2a_count, f2b_count, f2a_reference, f2b_reference  # noqa: E402


def test_f2a_basic():
    v = np.array([1, 2, 3, 6, 9.0])
    gr = np.array(["a", "a", "a", "", ""])
    gs = groups_of(gr)
    assert f2a_count(v, gs)[0] == 1  # cuerda 6 = 1+2+3


def test_f2b_basic():
    v = np.array([1, 2, 3, 4, 4, 6, 9.0])
    gr = np.array(["a", "a", "b", "b", "c", "c", ""])
    gs = groups_of(gr)
    assert f2b_count(v, gs)[0] == 1  # c = a + b  (1+3, 2+4)


def test_equivalence_random():
    rng = np.random.default_rng(3)
    for _ in range(200):
        g = int(rng.integers(2, 7))
        sizes = rng.integers(2, 4, g)
        gr = np.concatenate([[f"g{k}"] * s for k, s in enumerate(sizes)] + [[""] * int(rng.integers(0, 3))])
        v = rng.integers(0, 6, len(gr)).astype(float)
        v[rng.random(len(v)) < 0.1] = np.nan
        gs = groups_of(gr)
        assert f2a_count(v, gs)[0] == f2a_reference(v, gs)
        assert f2b_count(v, gs)[0] == f2b_reference(v, gs)
