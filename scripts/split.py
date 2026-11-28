"""Partición descubrimiento/confirmación por grupo_particion (semilla fija). Escribe solo IDs."""
import json
import sqlite3
import sys
import numpy as np

db, out = sys.argv[1], sys.argv[2]
c = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
fams = sorted(r[0] for r in c.execute("select distinct grupo_particion from cuerdas"))
rng = np.random.default_rng(20261127)
perm = rng.permutation(len(fams))
half = len(fams) // 2
split = {"seed": 20261127,
         "discovery": sorted(fams[i] for i in perm[:half]),
         "confirmation": sorted(fams[i] for i in perm[half:])}
json.dump(split, open(out, "w"), indent=0)
print(len(split["discovery"]), len(split["confirmation"]))
