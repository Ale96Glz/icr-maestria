"""Versiones corregidas de las figuras 33 y 35 (Pareto).

Usa los scripts de `D:/Tesis/ICR Revisar/scripts`, sin modificarlos, y guarda
los PNG en esta carpeta. Los valores son los mismos; solo cambian los títulos
y, en la figura 33, la posición de las etiquetas.

Requiere matplotlib, pandas, numpy, scikit-learn y adjustText:
    python generar_figuras_pareto.py [carpeta_de_scripts]
"""
from pathlib import Path
import shutil
import sys
import tempfile

sys.dont_write_bytecode = True
AQUI = Path(__file__).resolve().parent
SCRIPTS = sys.argv[1] if len(sys.argv) > 1 else "D:/Tesis/ICR Revisar/scripts"
sys.path.insert(0, SCRIPTS)

import numpy as np
import matplotlib.pyplot as plt
from adjustText import adjust_text

import fig_style as E
import pareto_reducido_diagnostico as R
import pareto_tradeoff_visual as T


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


def fig33_proyeccion():
    """Título sin la barra de LaTeX y etiquetas que no se tapan."""
    df = T.load_data()
    fig, ax = plt.subplots(figsize=(16, 12))
    # Ejes y márgenes primero: las etiquetas se acomodan según el tamaño final.
    T.set_zoom(ax, df, T.XCOL, T.YCOL)
    E.legend_below(fig, E.legend_full(), ncol=5, bottom=0.18)
    E.style_axis(ax, xlabel=E.LBL_SS_INTER_GEN, ylabel=E.LBL_LMS_INTER,
                 title="Proyección: $\\mathrm{SS}^{\\mathrm{inter,gen}}$ vs. "
                       "$\\mathrm{LMS}^{\\mathrm{inter}}$")
    T.add_ideal_guides(ax)
    for _, f in df.iterrows():
        rango = int(f["pareto_rank"])
        borde, ancho = E.edge_by_rank(rango)
        ax.scatter(
            f[T.XCOL], f[T.YCOL], c=E.color_family(f["_family"]),
            marker=E.marker_technique(f["_technique"]), s=E.size_lora(f["lora_pct"]),
            alpha=E.alpha_by_rank(rango), edgecolors=borde, linewidths=ancho,
            zorder=3 + (4 - rango))
    textos = [ax.text(f[T.XCOL], f[T.YCOL], E.fmt_config_with_rank(f), color=E.C_TEXT,
                      fontsize=E.FS_VALUE_DENSE, ha="center", va="center", zorder=8,
                      bbox=dict(E.VALUE_BBOX, boxstyle="round,pad=0.2"))
              for _, f in df.iterrows()]
    np.random.seed(0)
    fig.canvas.draw()
    # Contorno aproximado de cada marcador, para que las etiquetas no lo cubran.
    ang = np.linspace(0, 2 * np.pi, 8, endpoint=False)
    ox = np.concatenate([[x] + list(x + 0.22 * np.cos(ang)) for x in df[T.XCOL]])
    oy = np.concatenate([[y] + list(y + 0.33 * np.sin(ang)) for y in df[T.YCOL]])
    adjust_text(textos, x=ox, y=oy, target_x=df[T.XCOL].values, target_y=df[T.YCOL].values,
                ax=ax,
                expand=(1.12, 1.45), force_text=(0.5, 0.9), force_static=(0.4, 0.7),
                force_explode=(0.4, 0.8), iter_lim=3000, time_lim=20,
                arrowprops=dict(arrowstyle="-", color=E.C_SPINE, lw=0.9, zorder=7))
    fig.canvas.draw()
    cajas = [t.get_window_extent() for t in textos]
    encimadas = [(textos[i].get_text(), textos[j].get_text())
                 for i in range(len(cajas)) for j in range(i) if cajas[i].overlaps(cajas[j])]
    print("Figura 33, etiquetas encimadas:", encimadas or "ninguna")
    acercar_leyenda(fig)
    T.FIG_DIR = AQUI
    T.save_fig(fig, "pareto_tradeoff_ss_lms")


def fig35_pca():
    """Solo el acento de "configuración"."""
    original = R.style_axis
    R.style_axis = lambda ax, **k: original(
        ax, **{**k, "title": k["title"].replace("configuracion", "configuración")})
    with tempfile.TemporaryDirectory() as tmp:
        R.RED_DIR = Path(tmp)
        for d in ("datos", "figuras"):
            (R.RED_DIR / d).mkdir()
        R.reducir(*R.load())
        shutil.copy(R.RED_DIR / "figuras" / "pareto_pca_scatter_6d.png", AQUI)
    R.style_axis = original


if __name__ == "__main__":
    fig33_proyeccion()
    fig35_pca()
