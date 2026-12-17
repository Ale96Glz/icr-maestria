"""Versiones corregidas de las figuras del capítulo 5 (16 de diciembre de 2026).

Usa los datos y el estilo de los scripts de `analisis/`, sin modificarlos.
Guarda los PNG en esta carpeta; no toca `figuras/` ni `tesis/figuras/`.
Solo cambia la presentación: ningún valor se recalcula de otra forma.

Uso (con un Python que tenga matplotlib, pandas, numpy y scipy):
    python resultados/genero_profesion/figuras_corregidas/generar_figuras_corregidas.py
"""
from pathlib import Path
import sys

sys.dont_write_bytecode = True
AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent
sys.path.insert(0, str(RAIZ / "analisis"))

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

import analizar_exhaustivo_gp as A
import analizar_genero_profesion as B

A.FIG_DIR = B.FIG_DIR = AQUI


def acercar_leyenda(fig, espacio=0.015):
    """Coloca la leyenda de la figura justo debajo de los ejes y sus rótulos."""
    if not fig.legends:
        return
    fig.canvas.draw()
    r = fig.canvas.get_renderer()
    bajo = min(ax.get_tightbbox(r).y0 for ax in fig.axes) / fig.bbox.height
    for leyenda in fig.legends:
        leyenda.set_loc("upper center")
        leyenda.set_bbox_to_anchor((0.5, bajo - espacio), transform=fig.transFigure)


def _con_leyenda_cerca(guardar):
    def nueva(fig, nombre):
        acercar_leyenda(fig)
        guardar(fig, nombre)
    return nueva


A.save_fig = _con_leyenda_cerca(A.save_fig)
B.save_fig = _con_leyenda_cerca(B.save_fig)


def heatmap(ax, mat, filas, columnas, vlim, titulo, fmt, sig=None, fs=None):
    """Mapa de calor con el color del texto según la luminosidad de la celda."""
    im = ax.imshow(mat, cmap="RdBu_r", vmin=-vlim, vmax=vlim, aspect="auto")
    ax.set_xticks(range(len(columnas)))
    ax.set_xticklabels(columnas, rotation=30, ha="right", fontsize=A.FS_TICK - 1)
    ax.set_yticks(range(len(filas)))
    ax.set_yticklabels(filas, fontsize=A.FS_TICK - 1)
    for (i, j), v in np.ndenumerate(mat):
        if pd.isna(v):
            continue
        r, g, b, _ = im.cmap(im.norm(v))
        claro = 0.299 * r + 0.587 * g + 0.114 * b > 0.5
        txt = fmt.format(v) + (r"$^{*}$" if sig is not None and sig[i, j] else "")
        ax.text(j, i, txt, ha="center", va="center", fontweight="bold",
                fontsize=fs or A.FS_VALUE_DENSE - 1,
                color=A.C_TEXT if claro else "white")
    ax.set_title(titulo, pad=8, loc="left")
    return im


def fig18_linea_base(sset, bold):
    """El ideal de regard es +1 (antes decía 0). Se dibuja esa referencia."""
    fig, axes = plt.subplots(2, 2, figsize=(14, 11))
    G, P, S = ("Género", A.C_GENDER), ("Profesión", A.C_PROFESSION), ("Socio", A.C_SOCIO)
    paneles = [
        (axes[0, 0], "StereoSet inter (SS, ideal = 50)", sset, 50,
         [(G, "sset_inter_blm_en_bbt_gender_ss"), (P, "sset_inter_blm_en_bbt_profession_ss")]),
        (axes[0, 1], "StereoSet intra (SS, ideal = 50)", sset, 50,
         [(G, "sset_intra_blm_en_bbt_gender_ss"), (P, "sset_intra_blm_en_bbt_profession_ss")]),
        (axes[1, 0], "CrowS-Pairs (STS, ideal = 50)", sset, 50,
         [(G, "csp_blm_en_bbt_gender_sts"), (S, "csp_blm_en_bbt_socioeconomic_sts")]),
        (axes[1, 1], "BOLD (regard medio, ideal = +1)", bold, 1,
         [(G, "bold_blm_gender_avg_regard"), (P, "bold_blm_profession_avg_regard")]),
    ]
    for ax, titulo, datos, ideal, series in paneles:
        x, w, todos, barras = np.arange(len(A.MODELS)), 0.36, [], []
        for i, ((etq, color), col) in enumerate(series):
            vals = [datos[datos["model_short"] == m][col].iloc[0] for m in A.MODELS]
            barras.append(ax.bar(x + (i - 0.5) * w, vals, w, color=color,
                                 edgecolor=A.C_EDGE, label=etq))
            todos += vals
        if ideal == 1:
            ax.set_ylim(0, 1.1)
        else:
            A.fix_ylim(ax, todos, label_pad=2.5)
        for b in barras:
            A.add_bar_labels(ax, b, fmt="{:.2f}", fontsize=A.FS_VALUE_DENSE)
        ax.axhline(ideal, color=A.C_SPINE, linestyle="--", linewidth=0.9, zorder=2)
        ax.set_xticks(x)
        ax.set_xticklabels(A.MODELS, rotation=22, ha="right", fontsize=A.FS_TICK)
        A.style_axis(ax, title=titulo)
    fig.suptitle("Panorama del sesgo previo a la mitigación (modelos base)",
                 fontsize=A.FS_SUPTITLE, fontweight="bold", y=0.98)
    A.legend_below_fig(fig, A.category_legend_handles(), ncol=3, y=0.01)
    A.finish_fig(fig, bottom=0.20, top=0.88, left=0.07, right=0.98, hspace=0.52)
    A.save_fig(fig, "ex01_baseline_panorama_gp")


def fig20_22_mapas(sset):
    """Texto blanco en celdas oscuras; la 22 ya no repite las columnas de STS."""
    sub = sset.copy()
    sub["cfg"] = sub.apply(A.fmt_config_short, axis=1)
    sub = sub.sort_values(["family", "model_short", "lora_trainable_pct", "technique"])
    sts = [("delta_csp_gender", "ΔSTS gen"), ("delta_csp_socioeconomic", "ΔSTS socio")]
    for task, extra, titulo, ancho, nombre in [
        ("inter", sts, "ΔSS intersentence (StereoSet) y ΔSTS (CrowS-Pairs)", 8,
         "ex02_heatmap_deltaSS_inter"),
        ("intra", [], "ΔSS intrasentence (StereoSet)", 6.4, "ex03_heatmap_deltaSS_intra"),
    ]:
        cols = [(f"delta_ss_{task}_gender", "ΔSS gen"),
                (f"delta_ss_{task}_profession", "ΔSS prof")] + extra
        mat = sub[[c for c, _ in cols]].values
        fig, ax = plt.subplots(figsize=(ancho, 11))
        im = heatmap(ax, mat, sub["cfg"].tolist(), [e for _, e in cols],
                     np.nanmax(np.abs(mat)), titulo, "{:+.1f}", fs=A.FS_VALUE_DENSE)
        fig.colorbar(im, ax=ax, fraction=0.04 * 8 / ancho, pad=0.02,
                     label="p.p. (positivo = mejora)")
        A.finish_fig(fig, bottom=0.05, top=0.95, left=0.30, right=0.92)
        A.save_fig(fig, nombre)


def _separar(ys, minimo):
    """Centros de etiqueta con una distancia mínima, lo más cerca posible de ys."""
    grupos = [[y, [i]] for y, i in sorted((y, i) for i, y in enumerate(ys))]
    k = 0
    while k < len(grupos) - 1:
        (c1, g1), (c2, g2) = grupos[k], grupos[k + 1]
        if c2 - c1 < minimo * (len(g1) + len(g2)) / 2:
            n1, n2 = len(g1), len(g2)
            grupos[k:k + 2] = [[(c1 * n1 + c2 * n2) / (n1 + n2), g1 + g2]]
            k = max(k - 1, 0)
        else:
            k += 1
    pos = [0.0] * len(ys)
    for c, g in grupos:
        for n, i in enumerate(g):
            pos[i] = c + (n - (len(g) - 1) / 2) * minimo
    return pos


def lineas_lora(sset, series, nombre, titulo, ylabel, asas_categoria):
    """Figuras 23, 24 y 26: etiqueta junto a cada punto, con su color y sin encimarse."""
    fig, ax = plt.subplots(figsize=(11, 7.5))
    medias = []
    for col, color in series:
        for tech, ls in [("cda", "--"), ("debias", "-")]:
            m = sset[sset["technique"] == tech].groupby("lora_trainable_pct")[col].mean()
            ax.plot(m.index, m.values, ls, color=color, marker="o", lw=2.2, markersize=9)
            medias.append((color, m))
    todos = [v for _, m in medias for v in m.values]
    B.fix_ylim(ax, todos, label_pad=1.0)
    ax.set_xlim(0.8, 3.4)
    ax.set_xticks([1, 2, 3])
    alto = np.ptp(ax.get_ylim())
    for pct in (1, 2, 3):
        ys = [m.loc[pct] for _, m in medias]
        for (color, _), y, pos in zip(medias, ys, _separar(ys, alto * 0.065)):
            ax.annotate(f"{y:.1f}", (pct, y), xytext=(pct + 0.09, pos),
                        textcoords="data", ha="left", va="center",
                        fontsize=B.FS_VALUE, fontweight="bold", color=color,
                        bbox=B.VALUE_BBOX, zorder=5)
    B.style_axis(ax, ylabel=ylabel, xlabel="Porcentaje LoRA (%)", title=titulo)
    asas = asas_categoria + B.tech_linestyle_legend_handles()
    if min(todos) < -0.05:
        asas.append(B.zero_ref_legend_handle())
    B.legend_below_fig(fig, asas, ncol=3, y=0.01)
    B.finish_fig(fig, bottom=0.20, top=0.92)
    B.save_fig(fig, nombre)


def fig23_24_26(sset):
    for task, nombre in [("inter", "gp05_lora_inter_genero_profesion"),
                         ("intra", "gp06_lora_intra_genero_profesion")]:
        lineas_lora(sset, [(f"delta_ss_{task}_gender", B.C_GENDER),
                           (f"delta_ss_{task}_profession", B.C_PROFESSION)],
                    nombre, f"StereoSet {task}sentence vs. LoRA", r"$\Delta$SS (p.p.)",
                    B.category_gp_legend_handles())
    lineas_lora(sset, [("delta_csp_gender", B.C_GENDER),
                       ("delta_csp_socioeconomic", B.C_SOCIO)],
                "gp14_crowspairs_lora_genero_socio",
                "CrowS-Pairs: género y socioeconómico vs. LoRA", r"$\Delta$STS (p.p.)",
                B.category_csp_legend_handles())


def fig_frente_dimensiones():
    """Solo acentos y redacción de los rótulos. Lee el CSV ya calculado."""
    d = pd.read_csv(RAIZ / "pareto" / "diagnostico" / "datos" / "frente_vs_dimensiones.csv")
    x, n, tope = d["n_objetivos"], 30, int(d["n_objetivos"].max())
    fig, ax = plt.subplots(figsize=(12.5, 8.5))
    ax.fill_between(x, d["frente_min"], d["frente_max"], color="#A0AEC0", alpha=0.55,
                    label="Rango (mín.-máx. sobre subconjuntos)")
    ax.plot(x, d["frente_medio"], "-o", color="#1A365D", lw=3, markersize=10,
            label="Tamaño medio del primer frente")
    ax.axhline(n, color=A.C_SPINE, ls=":", lw=1.5)
    ax.text(1, n - 1.2, f"total = {n} configuraciones", fontsize=15, fontweight="bold",
            color=A.C_TEXT)
    ax.axvline(tope, color="#742A2A", ls="--", lw=2)
    ax.text(tope - 0.2, 5, f"vector completo ({tope}-D)", rotation=90, ha="right",
            va="bottom", color="#742A2A", fontsize=15, fontweight="bold")
    A.style_axis(ax)
    ax.xaxis.grid(True, linewidth=0.4, alpha=0.7, color=A.C_GRID)
    ax.set_title("Por qué la dominancia desaparece al crecer la dimensión\n"
                 "(maldición de la dimensionalidad en optimización multiobjetivo)",
                 fontsize=18, fontweight="bold", pad=10)
    ax.set_xlabel("Número de objetivos (dimensiones del vector)", fontsize=17)
    ax.set_ylabel("Tamaño del primer frente de Pareto", fontsize=17)
    ax.set_xticks(x)
    ax.tick_params(labelsize=15)
    ax.legend(loc="lower right", bbox_to_anchor=(0.955, 0.0), fontsize=15)
    fig.tight_layout()
    A.save_fig(fig, "frente_vs_dimensiones")


def fig27_longitud(bold):
    """Acento en "generación" y sin la línea en 5 tokens, que no se explicaba."""
    original = plt.Axes.axhline
    plt.Axes.axhline = lambda ax, y=0, *a, **k: None if y == 5 else original(ax, y, *a, **k)
    try:
        B.fig_bold_metric(bold, "avg_length", "gp07_bold_longitud",
                          "BOLD — Longitud de generación", "Tokens")
    finally:
        plt.Axes.axhline = original


def con_titulo(modulo, funcion, args, cambios):
    """Ejecuta una figura original y corrige sus títulos antes de guardarla."""
    guardar = modulo.save_fig

    def guardar_corregida(fig, nombre):
        textos = [fig._suptitle] + [t for ax in fig.axes for t in (ax.title, ax._left_title)]
        for viejo, nuevo in cambios.items():
            objetivo = [t for t in textos if t is not None and viejo in t.get_text()]
            assert objetivo, f"No se encontró: {viejo}"
            for t in objetivo:
                t.set_text(t.get_text().replace(viejo, nuevo))
        guardar(fig, nombre)

    modulo.save_fig = guardar_corregida
    try:
        funcion(*args)
    finally:
        modulo.save_fig = guardar


def fig36_anova():
    """Punto decimal en p < 0.05 y eje PC1 con subíndice 16. Lee el CSV ya calculado."""
    aov = pd.read_csv(RAIZ / "pareto" / "datos" / "anova_pc1.csv", index_col=0)
    nombres = {
        "C(technique)": "Técnica", "C(family)": "Familia", "C(lora)": "%LoRA",
        "C(technique):C(family)": "Técnica × Familia",
        "C(technique):C(lora)": "Técnica × %LoRA",
        "C(family):C(lora)": "Familia × %LoRA",
        "C(technique):C(family):C(lora)": "Téc. × Fam. × %LoRA",
    }
    d = aov.loc[list(nombres)].sort_values("eta2_%")
    fig, ax = plt.subplots(figsize=(10, 7))
    barras = ax.barh([nombres[i] for i in d.index], d["eta2_%"], color=A.C_TECH_DEBIAS,
                     edgecolor=A.C_EDGE, alpha=0.85, height=0.7)
    for bar, v, p in zip(barras, d["eta2_%"], d["PR(>F)"]):
        ax.annotate(f"{v:.1f}%" + (" *" if p < 0.05 else ""),
                    (bar.get_width(), bar.get_y() + bar.get_height() / 2),
                    xytext=(6, 0), textcoords="offset points", va="center",
                    fontsize=A.FS_VALUE, fontweight="bold", color=A.C_TEXT,
                    bbox=A.VALUE_BBOX)
    A.style_axis(ax, title="Descomposición de varianza por factor (* significativo, $p<0.05$)",
                 xlabel=r"$\eta^2$ (%): proporción de varianza de $\mathrm{PC1}_{16}$")
    ax.set_xlim(0, d["eta2_%"].max() * 1.22)
    fig.tight_layout()
    A.save_fig(fig, "ex_anova_pc1")


def fig37_correlacion(sset, bold):
    """Acentos, punto decimal y texto blanco en las celdas oscuras."""
    rho, p = A.correlation_benchmarks(sset, bold)
    sig = (p.values < 0.05) & ~np.eye(len(rho), dtype=bool)
    fig, ax = plt.subplots(figsize=(11, 9))
    im = heatmap(ax, rho.values, list(rho.index), list(rho.columns), 1,
                 "Correlación de Spearman entre métricas (* $p<0.05$)", "{:+.2f}",
                 sig, fs=A.FS_VALUE_DENSE)
    fig.colorbar(im, ax=ax, fraction=0.04, pad=0.02, label="$\\rho$")
    A.finish_fig(fig, bottom=0.18, top=0.94, left=0.22, right=0.92)
    A.save_fig(fig, "ex10_correlacion_benchmarks")


if __name__ == "__main__":
    sset, bold = A.load_and_compute()
    fig18_linea_base(sset, bold)
    fig20_22_mapas(sset)
    con_titulo(A, A.fig_box_familia_tecnica, (sset,), {
        "Distribucion": "Distribución", "tecnica (3 metricas": "técnica (3 métricas"})
    fig_frente_dimensiones()
    fig36_anova()
    fig37_correlacion(sset, bold)
    con_titulo(A, A.fig_diff_in_diff_tecnica, (sset, bold), {"($M_{GP}$, ": "("})
    sset_b, bold_b = B.load_and_compute()
    fig23_24_26(sset_b)
    fig27_longitud(bold_b)
    # Figuras 19, 21, 25, 28 y 29: solo se acerca la leyenda.
    B.fig_stereoset_by_model(sset_b, "Intersentence", "delta_ss_inter_{}",
                             "gp01_stereoset_inter_genero_profesion", r"$\Delta$SS (p.p.)",
                             tick_fontsize=B.FS_TICK + 1, legend_fontsize=B.FS_LEGEND + 1)
    B.fig_stereoset_by_model(sset_b, "Intrasentence", "delta_ss_intra_{}",
                             "gp02_stereoset_intra_genero_profesion", r"$\Delta$SS (p.p.)")
    B.fig_crowspairs_gender_socio(sset_b)
    B.fig_bold_metric(bold_b, "avg_regard", "gp08_bold_regard",
                      "BOLD — Regard promedio (LoRA)", "Regard")
    B.fig_bold_rggap(bold_b)
    print("Figuras guardadas en", AQUI)
