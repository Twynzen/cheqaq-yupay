"""Auditoría post hoc de P1 (v8, exploratoria). Solo conteos.
(a) ¿El valor máximo va primero aunque el grupo no contenga su total?
(b) Nulo que conserva «grande primero»: se barajan los primeros valores entre los grupos elegibles de la ficha
    (completos, m >= 3) y se cuenta en cuántos grupos el primero = suma del resto.
uso: python -I scripts/audit_p1.py DB SPLIT.json [--B 1999]"""
import argparse, json, pathlib, sqlite3, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))
import numpy as np  # noqa: E402
from quipu.data import load_fichas  # noqa: E402
from quipu.v6 import ordered_groups, p1_groups  # noqa: E402
ap = argparse.ArgumentParser(); ap.add_argument("db"); ap.add_argument("split"); ap.add_argument("--B", type=int, default=1999)
a = ap.parse_args()
proc = dict(sqlite3.connect(f"file:{a.db}?mode=ro", uri=True).execute("select codigo_qu, procedencia from quipus"))
sp = json.load(open(a.split)); rng = np.random.default_rng(20261129)
E = [f for f in load_fichas(a.db) if f.n_known >= 5]
for part in ("discovery", "confirmation"):
    fam = set(sp[part])
    for lab in ("Incahuasi", "resto"):
        n = mx1 = 0; e = 0.0; tot = np.zeros(a.B + 1); nf = 0; per = []
        for f in E:
            if f.particion not in fam or (proc.get(f.qu) == "Incahuasi") != (lab == "Incahuasi"):
                continue
            G = [f.valor[i] for i in ordered_groups(f.grupo) if len(i) >= 3 and np.isfinite(f.valor[i]).all()]
            for w in G:
                if (w == w.max()).sum() == 1 and not p1_groups(w, [np.arange(len(w))]):
                    n += 1; mx1 += int(np.argmax(w) == 0); e += 1 / len(w)
            if len(G) < 2:
                continue
            first = np.array([w[0] for w in G]); rest = np.array([w[1:].sum() for w in G])
            ok = np.array([(w[1:] > 0).sum() >= 2 for w in G])
            F = np.vstack([first[None, :], rng.permuted(np.tile(first, (a.B, 1)), axis=1)])
            c = ((F == rest) & ok).sum(1); tot += c
            if c[0]:
                nf += 1; per.append(int(c[0]))
        p = ((tot[1:] >= tot[0]).sum() + 1) / (a.B + 1)
        print(f"{part:12s} {lab:9s} | sin total: max 1.o {mx1}/{n} (esp 1/m {e:.1f}) | total en 1.a: obs {int(tot[0])} nulo {tot[1:].mean():.2f} p={p:.4f} fichas={nf} por_ficha={sorted(per, reverse=True)}")
