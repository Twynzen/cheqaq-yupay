"""Carga de fichas (codigo_qu, codigo_kh) como arreglos ordenados. Nunca concatena fichas KH."""
from __future__ import annotations
import sqlite3
from dataclasses import dataclass
import numpy as np


@dataclass
class Ficha:
    qu: str
    kh: str
    particion: str
    valor: np.ndarray         # float, NaN = valor no completo (NO cero)
    estado_valor: np.ndarray  # str
    color: np.ndarray         # str o '' si no hay color completo
    grupo: np.ndarray         # str o '' si grupo no resuelto
    posicion: np.ndarray      # int

    @property
    def n(self):
        return len(self.valor)

    @property
    def n_known(self):
        return int(np.isfinite(self.valor).sum())


SQL = """select codigo_qu, codigo_kh, grupo_particion, posicion, cuerda_uid, valor, estado_valor,
       case when estado_color in ('un_codigo','varios_codigos') then color else '' end,
       coalesce(grupo_uid,'')
from reto_color_valor_posicion
order by codigo_qu, codigo_kh, posicion, cuerda_uid"""


def load_fichas(db: str, zero_if_no_knots: bool = False) -> list[Ficha]:
    """zero_if_no_knots=True SOLO para análisis de sensibilidad declarado (no es el análisis principal)."""
    c = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
    rows = c.execute(SQL).fetchall()
    out, cur, key = [], [], None

    def flush():
        if not cur:
            return
        v = np.array([np.nan if r[5] is None else float(r[5]) for r in cur])
        ev = np.array([r[6] for r in cur])
        if zero_if_no_knots:
            v = np.where(ev == "sin_nudos_registrados", 0.0, v)
        out.append(Ficha(cur[0][0], cur[0][1], cur[0][2], v, ev,
                         np.array([r[7] for r in cur]), np.array([r[8] for r in cur]),
                         np.array([r[3] for r in cur])))

    for r in rows:
        k = (r[0], r[1])
        if k != key:
            flush()
            cur, key = [], k
        cur.append(r)
    flush()
    return out
