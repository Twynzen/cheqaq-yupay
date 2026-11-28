"""T2: auditoría agregada del corpus. Imprime solo conteos y distribuciones, nunca filas."""
import sqlite3, sys, json, collections
db = sys.argv[1]
c = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
q = lambda s: c.execute(s).fetchall()
print("estado_valor:", q("select estado_valor,count(*) from cuerdas group by 1 order by 2 desc"))
print("estado_color:", q("select estado_color,count(*) from cuerdas group by 1 order by 2 desc"))
print("conexion_estado:", q("select conexion_estado,count(*) from cuerdas group by 1 order by 2 desc"))
print("fuente:", q("select substr(cuerda_uid,1,instr(cuerda_uid,':')),count(*) from cuerdas group by 1"))
print("cuerdas con valor completo y color completo y pos>0:",
      q("select count(*) from cuerdas where estado_valor='suma_de_valores_registrados' and estado_color in ('un_codigo','varios_codigos') and posicion>0"))
print("n QU con colgantes:", q("select count(distinct codigo_qu) from cuerdas"))
print("n grupo_particion:", q("select count(distinct grupo_particion) from cuerdas"))
print("QU con >1 KH:", q("select count(*) from (select codigo_qu from unidad_fuente group by 1 having count(distinct codigo_kh)>1)"))
print("particion tamaño (QU por particion) dist:", collections.Counter(r[0] for r in q("select count(distinct codigo_qu) from cuerdas group by grupo_particion")))
# por ficha KH: tamaño y fracción con valor
rows = q("""select codigo_qu, r.codigo_kh, count(*), sum(estado_valor='suma_de_valores_registrados'),
            count(distinct grupo_uid), sum(grupo_uid is null)
            from reto_color_valor_posicion r group by 1,2""")
import statistics as st
n = [r[2] for r in rows]; fv = [r[3]/r[2] for r in rows]
print("fichas (QU,KH):", len(rows), "cuerdas/ficha mediana", st.median(n), "p90", sorted(n)[int(.9*len(n))], "max", max(n))
print("frac valor completo por ficha: mediana", round(st.median(fv),3), "fichas con >=80%:", sum(f>=.8 for f in fv), "con >=10 cuerdas valoradas:", sum(r[3]>=10 for r in rows))
print("fichas con grupos resueltos (>=2 grupos):", sum(r[4]>=2 for r in rows), "cuerdas sin grupo:", sum(r[5] for r in rows))
# posiciones repetidas / huecos
dup = q("select count(*) from (select codigo_kh,posicion,count(*) k from reto_color_valor_posicion group by 1,2 having k>1)")
print("pares (KH,posicion) repetidos:", dup)
print("posicion<=0:", q("select count(*) from cuerdas where posicion<=0 or posicion is null"))
# distribución de valores
vals = [r[0] for r in q("select valor from cuerdas where estado_valor='suma_de_valores_registrados'")]
print("valores: n", len(vals), "min", min(vals), "mediana", st.median(vals), "p99", sorted(vals)[int(.99*len(vals))], "max", max(vals),
      "enteros?", all(float(v).is_integer() for v in vals))
print("primer dígito:", sorted(collections.Counter(str(int(v))[0] for v in vals).items()))
print("ndígitos:", sorted(collections.Counter(len(str(int(v))) for v in vals).items()))
inc = collections.Counter()
for (j,) in q("select incidencias_json from cuerdas where incidencias_json is not null and incidencias_json not in ('[]','')"):
    try: inc.update(json.loads(j))
    except Exception: inc["<json no parseable>"] += 1
print("incidencias top:", inc.most_common(15))
print("tipos de nudo:", q("select tipo,count(*) from nudos group by 1 order by 2 desc limit 10"))
print("procedencia top:", q("select procedencia,count(*) from quipus group by 1 order by 2 desc limit 12"))
print("museo top:", q("select museo,count(*) from quipus group by 1 order by 2 desc limit 8"))
