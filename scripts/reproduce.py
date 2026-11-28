"""Reproducción desde cero: relanza cada corrida guardada con su misma configuración y compara los agregados.
uso: python -I scripts/reproduce.py [prefijo ...]   (por defecto: conf_ y disc_)
Sale con código 1 si algún agregado difiere."""
import json, pathlib, subprocess, sys
root = pathlib.Path(__file__).resolve().parents[1]
priv = root / "reports" / "private"; out = priv / "repro"; out.mkdir(exist_ok=True)
pref = tuple(sys.argv[1:]) or ("conf_", "disc_")
bad = 0
for f in sorted(priv.glob("*.json")):
    if not f.name.startswith(pref):
        continue
    d = json.load(open(f)); o = str(out / f.name)
    if "summary" in d:
        c = d["summary"]["config"]
        cmd = ["scripts/run_family.py", c["db"], c["split"], c["part"], c["null"], o, "--B", str(c["B"]), "--lmax", str(c["lmax"]),
               "--tol", str(c["tol"]), "--seed", str(c["seed"]), "--family", c["family"]] + (["--zero"] if c["zero"] else [])
    else:
        c = d["config"]
        cmd = ["scripts/run_color.py" if "color" in f.name else "scripts/run_v6.py", c["db"], c["split"], c["part"], o,
               "--B", str(c["B"]), "--seed", str(c["seed"])]
    subprocess.run([sys.executable, "-I"] + cmd, cwd=root, check=True, stdout=subprocess.DEVNULL)
    e = json.load(open(o))
    strip = lambda x: {k: v for k, v in x.items() if k not in ("seconds", "config", "per_ficha")}
    a, b = (strip(d["summary"]), strip(e["summary"])) if "summary" in d else (strip(d), strip(e))
    same = a == b and d.get("per_ficha") == e.get("per_ficha")
    bad += not same
    print(("IGUAL    " if same else "DISTINTO ") + f.name, flush=True)
sys.exit(1 if bad else 0)
