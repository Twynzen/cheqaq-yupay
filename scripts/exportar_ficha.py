"""Exporta una ficha del corpus al CSV que lee tool/simulador.html (posicion,valor,color,grupo,rgb,rgb2).
EL ARCHIVO CONTIENE VALORES DEL CORPUS: se escribe en reports/private/ y no se publica.
uso: python -I scripts/exportar_ficha.py DB QU [--out reports/private/fichas/QU.csv]
"""
import argparse, csv, pathlib, sqlite3, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))
import numpy as np  # noqa: E402
from quipu.data import load_fichas  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("db"); ap.add_argument("qu"); ap.add_argument("--out")
a = ap.parse_args()
c = sqlite3.connect(f"file:{a.db}?mode=ro", uri=True)
cat = {k: (r, g, b) for k, r, g, b in c.execute("select codigo, r, g, b from catalogo_colores")}
scale = 255 if max(max(v) for v in cat.values()) <= 1.0 else 1


def hexes(code):
    parts = [p for p in code.replace("-", ":").replace("%", ":").split(":") if p in cat]
    out = ["#%02X%02X%02X" % tuple(int(round(x * scale)) for x in cat[p]) for p in parts[:2]]
    return out + [""] * (2 - len(out))


fs = [f for f in load_fichas(a.db) if f.qu == a.qu]
if not fs:
    sys.exit(f"no existe {a.qu}")
f = max(fs, key=lambda x: x.n_known)
out = pathlib.Path(a.out or f"reports/private/fichas/{a.qu}.csv")
out.parent.mkdir(parents=True, exist_ok=True)
with open(out, "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["posicion", "valor", "color", "grupo", "rgb", "rgb2"])
    for i in range(f.n):
        h = hexes(f.color[i])
        w.writerow([i + 1, "" if not np.isfinite(f.valor[i]) else int(f.valor[i]), f.color[i].replace(",", ";"),
                    f.grupo[i], h[0], h[1]])
print(f"escrito {out}: {f.qu} ({f.kh}), {f.n} cuerdas")
