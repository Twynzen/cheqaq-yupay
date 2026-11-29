import csv
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

import numpy as np  # noqa: E402
from quipu.relations import sum_cord_matrix, sum_cords_reference  # noqa: E402
from quipu.nulls import permute  # noqa: E402

nan = np.nan


def test_simple_prev_next():
    v = np.array([3, 1, 2, 5, 7, 12, nan, 4, 4, 8])
    h = sum_cord_matrix(v, lmax=3)[0]
    assert h[0]      # 3 = 1+2 (siguiente)
    assert h[5]      # 12 = 5+7 (previo)
    assert h[9]      # 8 = 4+4 (previo)
    assert not h[6]  # un NaN nunca es cuerda suma


def test_nan_window_invalid():
    assert not sum_cord_matrix(np.array([2.0, nan, 1, 1]), lmax=3)[0][0]


def test_equivalence_with_reference():
    rng = np.random.default_rng(0)
    for _ in range(300):
        n = int(rng.integers(2, 25))
        v = rng.integers(0, 12, n).astype(float)  # incluye ceros (S1)
        v[rng.random(n) < 0.2] = nan
        for tol in (0, 1):
            assert (sum_cord_matrix(v, 6, tol)[0] == sum_cords_reference(v, 6, tol)).all()


def test_permute_preserves_missing_and_multiset():
    rng = np.random.default_rng(1)
    v = np.array([1, nan, 3, 4, nan, 6.0])
    V = permute(v, 50, rng)
    assert np.isnan(V[:, [1, 4]]).all()
    assert (np.sort(V[:, [0, 2, 3, 5]], axis=1) == [1, 3, 4, 6]).all()


def test_permute_within_blocks():
    rng = np.random.default_rng(2)
    v = np.array([1, 2, 3, 100, 200.0])
    V = permute(v, 50, rng, blocks=np.array(["a", "a", "a", "b", "b"]))
    assert (np.sort(V[:, :3], axis=1) == [1, 2, 3]).all()


def test_huanuco_qu10001_official_model():
    # Modelo oficial: estatal (800+700)+500=2000 ; local (800+580)+500=1880. Control documental.
    p = ROOT / "data/raw/huanuco-QU10001.csv"
    if not p.exists():
        import pytest
        pytest.skip("falta data/raw/huanuco-QU10001.csv (se descarga de la web del reto)")
    rows = [r for r in csv.DictReader(open(p, encoding="utf-8-sig")) if "." not in r["cuerda"]]
    est = sum(int(r["valor"]) for r in rows if r["tramo_comparado"] == "estatal")
    loc = sum(int(r["valor"]) for r in rows if r["tramo_comparado"] == "local")
    assert (est, loc) == (2000, 1880)


def test_trivial_zero_relations_excluded():
    v = np.array([5, 5, 0, 0, 0.0])
    h = sum_cord_matrix(v, lmax=4)[0]
    assert not h.any()  # 5 = 5+0 y 0 = 0+0 son triviales


def test_kfg_replica():
    from quipu.relations import kfg_sequence, kfg_pp_matrix
    v = np.array([12, 3, 0, 4, 5, 0, 9.0])  # 12 = 3+4+5 saltando ceros; 9 = 4+5 solo 2 sumandos -> no
    seq = kfg_sequence(v)
    h = kfg_pp_matrix(seq)[0]
    assert h[0] and h.sum() == 1


def test_lmin_minval_equivalence():
    rng = np.random.default_rng(4)
    for _ in range(200):
        n = int(rng.integers(3, 30))
        v = rng.integers(1, 15, n).astype(float)
        v[rng.random(n) < 0.1] = nan
        assert (sum_cord_matrix(v, 20, 0, 3, 11)[0] == sum_cords_reference(v, 20, 0, 3, 11)).all()
