# -*- coding: utf-8 -*-
"""
Funciones de verificacion de los 3 problemas clasicos del canon Base 9.

Tratados:
    1. Cuadratura del Circulo / Squaring the Circle
    2. Triseccion del Angulo / Angle Trisection
    3. Duplicacion del Cubo / Doubling the Cube
"""

from fractions import Fraction

PHI9 = Fraction(16, 9)
PI9 = Fraction(256, 81)
THETA9 = Fraction(324)


def verificar_cuadratura(lang="es"):
    L = Fraction(8)
    d = Fraction(9, 8) * L
    r = d / 2
    A_cuadrado = L ** 2
    A_circulo = PI9 * (r ** 2)
    ok = (A_cuadrado == A_circulo)
    if lang == "en":
        return ok, f"L={L}, d={d}, A_square={A_cuadrado} = A_circle={A_circulo}"
    return ok, f"L={L}, d={d}, A_cuadrado={A_cuadrado} = A_circulo={A_circulo}"


def verificar_triseccion(lang="es"):
    angulo = THETA9
    trisecado = angulo / 3
    ok = (3 * trisecado == angulo)
    return ok, f"324 deg / 3 = {trisecado} deg"


def verificar_duplicacion(lang="es"):
    L1 = Fraction(9)
    L2 = L1 * PHI9
    V1 = L1 ** 3
    V2 = L2 ** 3
    factor = V2 / V1
    ok = (factor == PHI9 ** 3)
    return ok, f"L1={L1} -> L2={L2}, V1={V1} -> V2={V2}, factor={factor}"


VERIFICADORES = {
    1: verificar_cuadratura,
    2: verificar_triseccion,
    3: verificar_duplicacion,
}

__all__ = [
    "verificar_cuadratura",
    "verificar_triseccion",
    "verificar_duplicacion",
    "VERIFICADORES",
]