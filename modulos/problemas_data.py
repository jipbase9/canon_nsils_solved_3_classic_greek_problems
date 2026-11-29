# -*- coding: utf-8 -*-
"""
Datos bilingües (ES / EN) de los 3 problemas clasicos del canon Base 9.
"""

TRATADOS_BILINGUE = {
    "es": [
        {
            "id": 1,
            "nombre": "Cuadratura del Circulo",
            "problema_original": "Construir un cuadrado con la misma area que un circulo dado usando regla y compas.",
            "estado_euclidiano": r"Imposible ($\pi$ trascendente, Lindemann 1882)",
            "reformulacion": r"A_{\text{cuadrado}} = A_{\text{círculo}} \;\;\text{con}\;\; \pi_9 = \frac{256}{81}",
            "explicacion": (
                r"En Base 9, la cuadratura es exacta. Con $\pi_9 = 256/81$, el área del círculo "
                r"de diámetro 9 es $\pi_9 \cdot (9/2)^2 = 64$. El área del cuadrado de lado 8 es $8^2 = 64$. "
                r"Son iguales. La fórmula $L = (8/9) \cdot d$ relaciona lado y diámetro."
            ),
            "conexion": "pi_9 = 256/81",
            "conexion_latex": r"$\pi_9 = \frac{256}{81}$",
            "estado": "Nativo de Base 9",
            "tipo": "clasico",
        },
        {
            "id": 2,
            "nombre": "Triseccion del Angulo",
            "problema_original": "Dividir un angulo arbitrario en 3 partes iguales usando regla y compas.",
            "estado_euclidiano": "Imposible (Wantzel 1837)",
            "reformulacion": r"\theta_3 = \frac{\theta}{3} \;\;\text{con ángulos canónicos}",
            "explicacion": (
                r"En Base 9, el ángulo pleno es 324 grados, que es divisible por 3 repetidamente. "
                r"$324/3 = 108$, $108/3 = 36$, $36/3 = 12$. La trisección es exacta porque $324 = 4 \cdot 81 = 4 \cdot 9^2$, "
                r"y $9^2$ es divisible por 3."
            ),
            "conexion": "T_9 = 1/3",
            "conexion_latex": r"$T_9 = \frac{1}{3}$",
            "estado": "Nativo de Base 9",
            "tipo": "clasico",
        },
        {
            "id": 3,
            "nombre": "Duplicacion del Cubo",
            "problema_original": "Construir un cubo con el doble de volumen que otro dado usando regla y compas.",
            "estado_euclidiano": r"Imposible ($\sqrt[3]{2}$ irracional)",
            "reformulacion": r"L_2 = L_1 \cdot \varphi_9,\quad V_2 = V_1 \cdot \varphi_9^3",
            "explicacion": (
                r"En Base 9, duplicar el cubo se hace multiplicando el lado por $\varphi_9 = 16/9$. "
                r"Con $L_1 = 9$, $L_2 = 9 \cdot 16/9 = 16$. $V_1 = 9^3 = 729$, $V_2 = 16^3 = 4096$. "
                r"El factor de volumen es $4096/729 = \varphi_9^3$. En Base 9, 'duplicar' significa "
                r"multiplicar por $\varphi_9^3$, no por 2 decimal."
            ),
            "conexion": "D_9 = phi_9 = 16/9",
            "conexion_latex": r"$D_9 = \varphi_9 = \frac{16}{9}$",
            "estado": "Nativo de Base 9",
            "tipo": "clasico",
        },
    ],
    "en": [
        {
            "id": 1,
            "nombre": "Squaring the Circle",
            "problema_original": "Construct a square with the same area as a given circle using straightedge and compass.",
            "estado_euclidiano": r"Impossible ($\pi$ transcendental, Lindemann 1882)",
            "reformulacion": r"A_{\text{square}} = A_{\text{circle}} \;\;\text{with}\;\; \pi_9 = \frac{256}{81}",
            "explicacion": (
                r"In Base 9, squaring the circle is exact. With $\pi_9 = 256/81$, the area of a circle "
                r"of diameter 9 is $\pi_9 \cdot (9/2)^2 = 64$. The area of a square of side 8 is $8^2 = 64$. "
                r"They are identical. The formula $L = (8/9) \cdot d$ relates side and diameter."
            ),
            "conexion": "pi_9 = 256/81",
            "conexion_latex": r"$\pi_9 = \frac{256}{81}$",
            "estado": "Native to Base 9",
            "tipo": "clasico",
        },
        {
            "id": 2,
            "nombre": "Angle Trisection",
            "problema_original": "Divide an arbitrary angle into 3 equal parts using straightedge and compass.",
            "estado_euclidiano": "Impossible (Wantzel 1837)",
            "reformulacion": r"\theta_3 = \frac{\theta}{3} \;\;\text{with canonical angles}",
            "explicacion": (
                r"In Base 9, the full circle is 324 degrees, which is repeatedly divisible by 3. "
                r"$324/3 = 108$, $108/3 = 36$, $36/3 = 12$. Trisection is exact because $324 = 4 \cdot 81 = 4 \cdot 9^2$, "
                r"and $9^2$ is divisible by 3."
            ),
            "conexion": "T_9 = 1/3",
            "conexion_latex": r"$T_9 = \frac{1}{3}$",
            "estado": "Native to Base 9",
            "tipo": "clasico",
        },
        {
            "id": 3,
            "nombre": "Doubling the Cube",
            "problema_original": "Construct a cube with twice the volume of a given cube using straightedge and compass.",
            "estado_euclidiano": r"Impossible ($\sqrt[3]{2}$ irrational)",
            "reformulacion": r"L_2 = L_1 \cdot \varphi_9,\quad V_2 = V_1 \cdot \varphi_9^3",
            "explicacion": (
                r"In Base 9, doubling the cube is performed by multiplying the side by $\varphi_9 = 16/9$. "
                r"With $L_1 = 9$, $L_2 = 9 \cdot 16/9 = 16$. $V_1 = 9^3 = 729$, $V_2 = 16^3 = 4096$. "
                r"The volume factor is $4096/729 = \varphi_9^3$. In Base 9, 'doubling' means "
                r"multiplying by $\varphi_9^3$, rather than decimal 2."
            ),
            "conexion": "D_9 = phi_9 = 16/9",
            "conexion_latex": r"$D_9 = \varphi_9 = \frac{16}{9}$",
            "estado": "Native to Base 9",
            "tipo": "clasico",
        },
    ],
}

TRATADOS = TRATADOS_BILINGUE["es"]

__all__ = ["TRATADOS", "TRATADOS_BILINGUE"]