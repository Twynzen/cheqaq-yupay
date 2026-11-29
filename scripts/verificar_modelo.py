"""Verifica las sumas del modelo de Huánuco (QU10001) paso a paso y lista lo que no cuadra.
El modelo es público (web del reto); este script no usa el corpus arqueológico.
uso: python -I scripts/verificar_modelo.py data/raw/huanuco-QU10001.csv
"""
import csv, sys

GRUPOS = [("1-2", 1, 2, "albañiles y agricultores"), ("3-6", 3, 6, "yanaconas y mitmas"),
          ("7-12", 7, 12, "extractores, tejedores y tintoreros"), ("13-21", 13, 21, "pastores, productores, cazadores y artesanos"),
          ("22-24", 22, 24, "servicios de tambo y otros"), ("25", 25, 25, "soldados y hamaqueros"),
          ("26", 26, 26, "agricultores y otros servicios locales")]
rows = list(csv.DictReader(open(sys.argv[1], encoding="utf-8-sig")))
main = {int(r["cuerda"]): r for r in rows if "." not in r["cuerda"]}
subs = [r for r in rows if "." in r["cuerda"]]
val = lambda a, b: [int(main[i]["valor"]) for i in range(a, b + 1)]  # noqa: E731
ok = True


def check(nombre, obtenido, esperado):
    global ok
    bien = obtenido == esperado
    ok &= bien
    print(f"  {'OK ' if bien else 'NO '} {nombre}: {obtenido}" + ("" if bien else f" (se esperaba {esperado})"))


print("Subtotales por grupo")
tot = {}
for nombre, a, b, que in GRUPOS:
    v = val(a, b); tot[nombre] = sum(v)
    print(f"  cuerdas {nombre:5s} {' + '.join(map(str, v)):42s} = {sum(v):5d}  {'redondo' if sum(v) % 100 == 0 else '       '}  {que}")

print("Bloques, según la columna tramo_comparado de la ficha")
for tramo in ("estatal", "local", "fuera_del_resumen"):
    print(f"  {tramo:18s} {sum(int(r['valor']) for r in main.values() if r['tramo_comparado'] == tramo):5d}")

print("Comprobaciones")
check("bloque estatal (800 + 700) + 500", tot["1-2"] + tot["3-6"] + tot["25"], 2000)
check("bloque local (800 + 580) + 500", tot["7-12"] + tot["13-21"] + tot["26"], 1880)
check("suma del tramo estatal en la ficha", sum(int(r["valor"]) for r in main.values() if r["tramo_comparado"] == "estatal"), 2000)
check("suma del tramo local en la ficha", sum(int(r["valor"]) for r in main.values() if r["tramo_comparado"] == "local"), 1880)
check("cuerdas de tambo, fuera de los dos bloques", tot["22-24"], 148)
check("total de las 26 cuerdas colgantes", sum(tot.values()), 2000 + 1880 + 148)
check("extractores 120 + 60 + 120 + 60", sum(val(7, 10)), 360)
check("tejedores y tintoreros 400 + 40", sum(val(11, 12)), 440)
check("productores 40 + 40 + 40 + 60", sum(val(14, 17)), 180)
check("artesanos 40 + 40 + 40", sum(val(19, 21)), 120)
check("mineros de oro = 3 de cada 100 sobre 4.000", int(main[7]["valor"]), 4000 * 3 // 100)
check("valores múltiplos de 10", sum(int(r["valor"]) % 10 == 0 for r in main.values()), 25)

print("Lo que no cuadra o queda abierto")
print(f"  - El bloque local no es simétrico con el estatal: {tot['13-21']} frente a {tot['3-6']}; los totales son 1.880 y 2.000.")
print(f"  - Las cuerdas 22 a 24 ({' + '.join(map(str, val(22, 24)))} = {tot['22-24']}) no entran en ningún bloque. La 22 vale 68, el único valor que no es múltiplo de 10.")
print(f"  - Las subsidiarias ({', '.join(r['cuerda'] + ' = ' + r['valor'] for r in subs)}) quedan fuera del resumen.")
print("  - El total de 4.028 no es 4.000 (cuatro waranqas).")
sys.exit(0 if ok else 1)
