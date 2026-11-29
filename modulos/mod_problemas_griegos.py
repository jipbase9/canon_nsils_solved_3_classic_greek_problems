# -*- coding: utf-8 -*-
"""
Modulo Streamlit: Resolucion a los 3 Problemas Clasicos (ES / EN).

Reune los 3 tratados clasicos del canon Base 9 con apoyo visual:
    1. Cuadratura del Circulo / Squaring the Circle
    2. Triseccion del Angulo / Angle Trisection
    3. Duplicacion del Cubo / Doubling the Cube
"""

from fractions import Fraction
import numpy as np
import plotly.graph_objects as go
import streamlit as st

from modulos.problemas_data import TRATADOS_BILINGUE
from modulos.problemas_verificadores import VERIFICADORES

PHI9 = Fraction(16, 9)
PI9 = Fraction(256, 81)
THETA9 = Fraction(324)


TEXTOS_UI = {
    "es": {
        "header": "Resolucion a los 3 Problemas Clasicos",
        "caption": (
            "Los 3 problemas clasicos de la geometria resueltos en el canon Base 9: "
            "Cuadratura del Circulo, Triseccion del Angulo y Duplicacion del Cubo."
        ),
        "tabs": [
            "Lista de Tratados",
            "Detalle y Reformulacion",
            "Test de Verificacion",
            "Resumen",
        ],
        "lista_sub": "Los 3 Problemas Clasicos del Canon Base 9",
        "tabla_header": "| ID | Tratado | Estado Euclidiano | Estado Base 9 | Conexion |",
        "metric_total": "Total de problemas clasicos",
        "metric_nativos": "Nativos exactos en Base 9",
        "detalle_sub": "Detalle y Reformulacion",
        "select_label": "Selecciona un problema clasico",
        "lbl_original": "Problema original:",
        "lbl_base10": "Estado en Base 10:",
        "lbl_base9": "Formulacion en Base 9:",
        "lbl_explicacion": "Explicacion:",
        "lbl_datos": "Datos",
        "lbl_conexion": "Conexion",
        "lbl_estado": "Estado",
        "lbl_verif_vivo": "Verificacion en vivo",
        "verif_ok": "Verificacion correcta",
        "verif_fail": "Verificacion fallida",
        "verif_err": "No verificable",
        "verif_none": "Este tratado no tiene verificacion automatica.",
        "lbl_visual": "Apoyo visual geometrico",
        "test_sub": "Test de Verificacion de los 3 Problemas Clasicos",
        "test_desc": "Este test verifica los 3 problemas clasicos usando `Fraction` puro.",
        "test_btn": "Ejecutar test completo",
        "test_spinner": "Ejecutando verificaciones...",
        "test_res": "Resultados",
        "test_sum": "Resumen",
        "m_total": "Total",
        "m_ok": "Correctas",
        "m_fail": "Fallidas",
        "test_all_ok": "LOS 3 PROBLEMAS CLASICOS VERIFICADOS",
        "resumen_sub": "Resumen de los 3 Problemas Clasicos",
        "res_prob": "Problema:",
        "res_form": "Formulacion Base 9:",
        "res_con": "Conexion:",
        "res_est": "Estado:",
        "nota_final": (
            "### Nota sobre los Problemas Clasicos\n\n"
            "Los tres problemas clasicos de la geometria griega (**Cuadratura del Circulo**, "
            "**Triseccion del Angulo** y **Duplicacion del Cubo**) son **imposibles** con regla "
            "y compas en Base 10, pero son **nativos y exactos** en el Sistema Base 9."
        ),
        "fig_cuad_title": "Cuadratura Exacta Base 9",
        "fig_cuad_circ": "Círculo",
        "fig_cuad_sq": "Cuadrado",
        "fig_tris_title": "Trisección del Ángulo Pleno (Θ₉ = 324°)",
        "fig_tris_circ": "Círculo Pleno (Θ₉ = 324°)",
        "fig_tris_ray": "Radio",
        "fig_tris_canon": "Canon",
        "fig_dup_title": "Duplicación Armónica del Cubo",
        "fig_dup_orig": "Cubo original",
        "fig_dup_scaled": "Cubo duplicado",
    },
    "en": {
        "header": "Solution to the 3 Classical Problems",
        "caption": (
            "The 3 classical problems of geometry solved in the Base 9 canon: "
            "Squaring the Circle, Angle Trisection, and Doubling the Cube."
        ),
        "tabs": [
            "Treatises List",
            "Detail & Formulation",
            "Verification Test",
            "Summary",
        ],
        "lista_sub": "The 3 Classical Problems of the Base 9 Canon",
        "tabla_header": "| ID | Treatise | Euclidean Status | Base 9 Status | Connection |",
        "metric_total": "Total classical problems",
        "metric_nativos": "Exact natives in Base 9",
        "detalle_sub": "Detail & Formulation",
        "select_label": "Select a classical problem",
        "lbl_original": "Original problem:",
        "lbl_base10": "Base 10 status:",
        "lbl_base9": "Base 9 formulation:",
        "lbl_explicacion": "Explanation:",
        "lbl_datos": "Data",
        "lbl_conexion": "Connection",
        "lbl_estado": "Status",
        "lbl_verif_vivo": "Live verification",
        "verif_ok": "Verification passed",
        "verif_fail": "Verification failed",
        "verif_err": "Not verifiable",
        "verif_none": "This treatise has no automatic verification.",
        "lbl_visual": "Geometric visual support",
        "test_sub": "Verification Test of the 3 Classical Problems",
        "test_desc": "This test verifies the 3 classical problems using pure `Fraction` arithmetic.",
        "test_btn": "Run full test",
        "test_spinner": "Running verifications...",
        "test_res": "Results",
        "test_sum": "Summary",
        "m_total": "Total",
        "m_ok": "Passed",
        "m_fail": "Failed",
        "test_all_ok": "ALL 3 CLASSICAL PROBLEMS VERIFIED",
        "resumen_sub": "Summary of the 3 Classical Problems",
        "res_prob": "Problem:",
        "res_form": "Base 9 formulation:",
        "res_con": "Connection:",
        "res_est": "Status:",
        "nota_final": (
            "### Note on the Classical Problems\n\n"
            "The three classical problems of Greek geometry (**Squaring the Circle**, "
            "**Angle Trisection**, and **Doubling the Cube**) are **impossible** with straightedge "
            "and compass in Base 10, yet they are **native and exact** in the Base 9 System."
        ),
        "fig_cuad_title": "Exact Base 9 Squaring",
        "fig_cuad_circ": "Circle",
        "fig_cuad_sq": "Square",
        "fig_tris_title": "Full Angle Trisection (Θ₉ = 324°)",
        "fig_tris_circ": "Full Circle (Θ₉ = 324°)",
        "fig_tris_ray": "Ray",
        "fig_tris_canon": "Canon",
        "fig_dup_title": "Harmonic Doubling of the Cube",
        "fig_dup_orig": "Original cube",
        "fig_dup_scaled": "Doubled cube",
    },
}


def _limpiar_latex(expr: str) -> str:
    """Elimina delimitadores $ o $$ externos para pasarlo limpio a st.latex()."""
    expr = expr.strip()
    if expr.startswith("$$") and expr.endswith("$$"):
        return expr[2:-2].strip()
    if expr.startswith("$") and expr.endswith("$"):
        return expr[1:-1].strip()
    return expr


def _render_texto_con_formulas(texto: str):
    """Renderiza parrafos que mezclan texto y formulas LaTeX en Streamlit."""
    st.markdown(texto)


def _render_tarjeta_dato(etiqueta: str, valor_latex: str):
    """Renderiza una tarjeta de dato con soporte completo para formulas LaTeX."""
    with st.container(border=True):
        st.caption(etiqueta)
        st.markdown(f"#### {valor_latex}")


def _construir_grafico_problema(tid: int, lang: str, tema_actual: str) -> go.Figure | None:
    """Construye el grafico de apoyo visual para cada uno de los 3 problemas clasicos."""
    t_ui = TEXTOS_UI[lang]
    color_texto = "#e0e0e0" if tema_actual == "Oscuro" else "#1a1a2e"
    template = "plotly_dark" if tema_actual == "Oscuro" else "plotly_white"

    if tid == 1:
        L = Fraction(8)
        d = Fraction(9, 8) * L
        r = float(d) / 2.0
        h = float(L) / 2.0

        theta = np.linspace(0, 2 * np.pi, 200)
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=r * np.cos(theta),
            y=r * np.sin(theta),
            mode="lines",
            name=f"{t_ui['fig_cuad_circ']} (d={d})",
            line=dict(color="#4ecdc4", width=3),
        ))
        fig.add_trace(go.Scatter(
            x=[-h, h, h, -h, -h],
            y=[-h, -h, h, h, -h],
            mode="lines",
            name=f"{t_ui['fig_cuad_sq']} (L={L})",
            line=dict(color="#ffd700", width=3),
        ))
        fig.update_layout(
            title=t_ui["fig_cuad_title"],
            template=template,
            height=520,
            yaxis=dict(scaleanchor="x", scaleratio=1),
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font=dict(color=color_texto),
        )
        return fig

    if tid == 2:
        fig = go.Figure()
        escala = 360.0 / 324.0
        theta = np.linspace(0, 2 * np.pi, 300)
        fig.add_trace(go.Scatter(
            x=np.cos(theta),
            y=np.sin(theta),
            mode="lines",
            name=t_ui["fig_tris_circ"],
            line=dict(color="#4ecdc4", width=4),
        ))

        angulos_canon = [0, 108, 216]
        colores = ["#ff6b6b", "#ffd700", "#ff6b6b"]
        for ang_canon, color in zip(angulos_canon, colores):
            ang_pantalla = ang_canon * escala
            rad = np.radians(ang_pantalla)
            fig.add_trace(go.Scatter(
                x=[0, np.cos(rad)],
                y=[0, np.sin(rad)],
                mode="lines+text",
                line=dict(color=color, width=3),
                text=["", f"{ang_canon}°"],
                textposition="top center",
                textfont=dict(size=15, color=color),
                name=f"{t_ui['fig_tris_ray']} {ang_canon}° ({t_ui['fig_tris_canon']})",
            ))

        fig.add_annotation(
            x=0,
            y=0,
            text="3 × 108° = 324°",
            showarrow=False,
            font=dict(size=18, color="white"),
            bgcolor="rgba(0,0,0,0.7)",
            borderpad=8,
        )
        fig.update_layout(
            title=t_ui["fig_tris_title"],
            template=template,
            height=580,
            xaxis=dict(range=[-1.3, 1.3], showgrid=False, zeroline=False, showticklabels=False),
            yaxis=dict(range=[-1.3, 1.3], showgrid=False, zeroline=False, showticklabels=False, scaleanchor="x", scaleratio=1),
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font=dict(color=color_texto),
            legend=dict(orientation="h", y=1.1, x=0.5, xanchor="center"),
        )
        return fig

    if tid == 3:
        L1 = Fraction(9)
        L2 = L1 * PHI9
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=[0, float(L1), float(L1), 0, 0],
            y=[0, 0, float(L1), float(L1), 0],
            mode="lines",
            name=f"{t_ui['fig_dup_orig']} (L={L1})",
            line=dict(color="#4ecdc4", width=3),
        ))
        fig.add_trace(go.Scatter(
            x=[0, float(L2), float(L2), 0, 0],
            y=[0, 0, float(L2), float(L2), 0],
            mode="lines",
            name=f"{t_ui['fig_dup_scaled']} (L={L2})",
            line=dict(color="#ffd700", width=3, dash="dash"),
        ))
        fig.update_layout(
            title=t_ui["fig_dup_title"],
            template=template,
            height=520,
            yaxis=dict(scaleanchor="x", scaleratio=1),
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font=dict(color=color_texto),
        )
        return fig

    return None


def render(tema_actual):
    col_title, col_lang = st.columns([4, 1])
    with col_lang:
        idioma_sel = st.radio(
            "Idioma / Language",
            ["🇪🇸 Español", "🇬🇧 English"],
            horizontal=True,
            label_visibility="collapsed",
            key="clasicos_lang_switch",
        )

    lang = "en" if "English" in idioma_sel else "es"
    t_ui = TEXTOS_UI[lang]
    tratados = TRATADOS_BILINGUE[lang]

    with col_title:
        st.header(t_ui["header"])
    st.caption(t_ui["caption"])

    tab_lista, tab_detalle, tab_test, tab_resumen = st.tabs(t_ui["tabs"])

    # ============================================================
    # TAB 1: LISTA
    # ============================================================
    with tab_lista:
        st.subheader(t_ui["lista_sub"])

        filas_md = [
            t_ui["tabla_header"],
            "| :---: | :--- | :--- | :--- | :---: |",
        ]
        for t in tratados:
            con_md = t.get("conexion_latex", t["conexion"])
            filas_md.append(
                f"| {t['id']} | {t['nombre']} | {t['estado_euclidiano']} | "
                f"{t['estado']} | {con_md} |"
            )
        st.markdown("\n".join(filas_md))

        st.markdown("---")
        col1, col2 = st.columns(2)
        with col1:
            st.metric(t_ui["metric_total"], len(tratados))
        with col2:
            clasicos = sum(1 for t in tratados if t["tipo"] == "clasico")
            st.metric(t_ui["metric_nativos"], clasicos)

    # ============================================================
    # TAB 2: DETALLE
    # ============================================================
    with tab_detalle:
        st.subheader(t_ui["detalle_sub"])

        tratado_sel = st.selectbox(
            t_ui["select_label"],
            tratados,
            format_func=lambda t: f"{t['id']}. {t['nombre']}",
            key=f"tratado_detalle_sel_{lang}",
        )

        st.markdown("---")

        col1, col2 = st.columns([2, 1])

        with col1:
            st.markdown(f"### {tratado_sel['nombre']}")

            st.markdown(f"**{t_ui['lbl_original']}**")
            st.info(tratado_sel["problema_original"])

            st.markdown(f"**{t_ui['lbl_base10']}**")
            st.warning(tratado_sel["estado_euclidiano"])

            st.markdown(f"**{t_ui['lbl_base9']}**")
            st.latex(_limpiar_latex(tratado_sel["reformulacion"]))

            st.markdown(f"**{t_ui['lbl_explicacion']}**")
            _render_texto_con_formulas(tratado_sel["explicacion"])

        with col2:
            st.markdown(f"### {t_ui['lbl_datos']}")
            _render_tarjeta_dato(
                t_ui["lbl_conexion"],
                tratado_sel.get("conexion_latex", tratado_sel["conexion"]),
            )
            _render_tarjeta_dato(
                t_ui["lbl_estado"],
                tratado_sel["estado"],
            )

        st.markdown("---")
        st.markdown(f"### {t_ui['lbl_verif_vivo']}")

        if tratado_sel["id"] in VERIFICADORES:
            try:
                ok, detalle = VERIFICADORES[tratado_sel["id"]](lang=lang)
                if ok:
                    st.success(f"{t_ui['verif_ok']}: {detalle}")
                else:
                    st.error(f"{t_ui['verif_fail']}: {detalle}")
            except Exception as e:
                st.warning(f"{t_ui['verif_err']}: {e}")
        else:
            st.info(t_ui["verif_none"])

        fig = _construir_grafico_problema(tratado_sel["id"], lang, tema_actual)
        if fig is not None:
            st.markdown("---")
            st.markdown(f"### {t_ui['lbl_visual']}")
            st.plotly_chart(fig, use_container_width=True)

    # ============================================================
    # TAB 3: TEST
    # ============================================================
    with tab_test:
        st.subheader(t_ui["test_sub"])
        st.markdown(t_ui["test_desc"])

        if st.button(t_ui["test_btn"], type="primary", key=f"run_test_{lang}"):
            with st.spinner(t_ui["test_spinner"]):
                resultados = []

                for t in tratados:
                    tid = t["id"]
                    if tid in VERIFICADORES:
                        ok, det = VERIFICADORES[tid](lang=lang)
                        resultados.append((f"{tid}. {t['nombre']}", ok, det))

                st.markdown("---")
                st.markdown(f"### {t_ui['test_res']}")

                for nombre, ok, det in resultados:
                    if ok:
                        st.success(f"{nombre}: {det}")
                    else:
                        st.error(f"{nombre}: {det}")

                total = len(resultados)
                correctas = sum(1 for _, ok, _ in resultados if ok)

                st.markdown("---")
                st.markdown(f"### {t_ui['test_sum']}")
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.metric(t_ui["m_total"], total)
                with col2:
                    st.metric(t_ui["m_ok"], correctas)
                with col3:
                    st.metric(t_ui["m_fail"], total - correctas)

                if correctas == total:
                    st.balloons()
                    st.success(t_ui["test_all_ok"])

    # ============================================================
    # TAB 4: RESUMEN
    # ============================================================
    with tab_resumen:
        st.subheader(t_ui["resumen_sub"])

        for t in tratados:
            with st.expander(f"{t['id']}. {t['nombre']}"):
                st.markdown(f"**{t_ui['res_prob']}** {t['problema_original']}")
                st.markdown(f"**{t_ui['res_form']}**")
                st.latex(_limpiar_latex(t["reformulacion"]))
                con_res = t.get("conexion_latex", t["conexion"])
                st.markdown(f"**{t_ui['res_con']}** {con_res}")
                st.markdown(f"**{t_ui['res_est']}** {t['estado']}")

        st.markdown("---")
        st.markdown(t_ui["nota_final"])


__all__ = ["render"]