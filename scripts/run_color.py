"""A1 y A2 (PROTOCOL v5). Solo agregados.
uso: python -I scripts/run_color.py DB SPLIT.json {discovery|confirmation} OUT.json [--B 999]
"""
import argparse, json, pathlib, sys, time
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))
import numpy as np  # noqa: E402
from quipu.data import load_fichas  # noqa: E402
from quipu.nulls import permute  # noqa: E402
from quipu.color import a1_masks, a1_counts, a2_counts  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("db"); ap.add_argument("split"); ap.add_argument("part"); ap.add_argument("out")
ap.add_argument("--B", type=int, default=999); ap.add_argument("--seed", type=int, default=20261128)
a = ap.parse_args()
fams = set(json.load(open(a.split))[a.part])
fichas = [f for f in load_fichas(a.db) if f.particion in fams and f.n_known >= 5]
rng = np.random.default_rng(a.seed)
t0 = time.time()

# A1
C = np.zeros(a.B + 1, np.int64); R = np.zeros(a.B + 1, np.int64); n_a1 = 0
for f in fichas:
    masks = a1_masks(f.color)
    if not masks:
        continue
    c0, r0 = a1_counts(f.valor[None, :], masks)
    C[0] += c0[0]; R[0] += r0[0]
    chunk = 200 if f.n < 300 else 20
    for s in range(0, a.B, chunk):
        b = min(chunk, a.B - s)
        cb, rb = a1_counts(permute(f.valor, b, rng), masks)
        C[1 + s:1 + s + b] += cb; R[1 + s:1 + s + b] += rb
    n_a1 += 1
frac = C / np.maximum(R, 1)
a1 = {"fichas": n_a1, "relaciones_evaluables_obs": int(R[0]), "acopladas_obs": int(C[0]),
      "frac_obs": float(frac[0]), "frac_null_mean": float(frac[1:].mean()),
      "frac_null_ci95": [float(np.percentile(frac[1:], 2.5)), float(np.percentile(frac[1:], 97.5))],
      "rel_null_mean": float(R[1:].mean()),
      "p_mayor": float(((frac[1:] >= frac[0]).sum() + 1) / (a.B + 1)),
      "p_menor": float(((frac[1:] <= frac[0]).sum() + 1) / (a.B + 1))}

# A2
A = np.zeros((a.B + 1, 4), np.int64); n_a2 = 0
for f in fichas:
    r = a2_counts(f.color, f.grupo, a.B, rng)
    if r is None:
        continue
    A += r; n_a2 += 1
pb = A[:, 0] / np.maximum(A[:, 1], 1); pw = A[:, 2] / np.maximum(A[:, 3], 1); D = pb - pw
a2 = {"fichas": n_a2, "limites_obs": int(A[0, 1]), "dentro_obs": int(A[0, 3]),
      "p_cambio_en_limite_obs": float(pb[0]), "p_cambio_dentro_obs": float(pw[0]), "D_obs": float(D[0]),
      "p_cambio_en_limite_null_mean": float(pb[1:].mean()), "D_null_mean": float(D[1:].mean()),
      "D_null_ci95": [float(np.percentile(D[1:], 2.5)), float(np.percentile(D[1:], 97.5))],
      "p": float(((D[1:] >= D[0]).sum() + 1) / (a.B + 1))}
out = {"config": vars(a), "seconds": round(time.time() - t0, 1), "A1": a1, "A2": a2}
pathlib.Path(a.out).parent.mkdir(parents=True, exist_ok=True)
json.dump(out, open(a.out, "w"), indent=1)
print(json.dumps(out, indent=1))
