"""Versiones corregidas de las figuras 33, 34 y 35 (Pareto).

Usa los scripts de `D:/Tesis/ICR Revisar/scripts`, sin modificarlos, y guarda
los PNG en esta carpeta. Los valores son los mismos; solo cambian los títulos
y la posición de las etiquetas.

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
import pareto_frentes_visual as P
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


def etiquetar(fig, ax, df, formato, tam, nombre):
    """Etiquetas unidas a su punto, sin taparse entre sí ni cubrir los marcadores."""
    xs, ys = df[T.XCOL].values, df[T.YCOL].values
    textos = [ax.text(x, y, formato(f), color=E.C_TEXT, fontsize=tam, ha="center",
                      va="center", zorder=8, bbox=dict(E.VALUE_BBOX, boxstyle="round,pad=0.2"))
              for x, y, (_, f) in zip(xs, ys, df.iterrows())]
    # Contorno aproximado de cada marcador, para que las etiquetas no lo cubran.
    ang = np.linspace(0, 2 * np.pi, 8, endpoint=False)
    ox = np.concatenate([[x] + list(x + 0.22 * np.cos(ang)) for x in xs])
    oy = np.concatenate([[y] + list(y + 0.33 * np.sin(ang)) for y in ys])
    np.random.seed(0)
    fig.canvas.draw()
    adjust_text(textos, x=ox, y=oy, target_x=xs, target_y=ys, ax=ax,
                expand=(1.12, 1.45), force_text=(0.5, 0.9), force_static=(0.4, 0.7),
                force_explode=(0.4, 0.8), iter_lim=3000, time_lim=20,
                arrowprops=dict(arrowstyle="-", color=E.C_SPINE, lw=0.9, zorder=7))
    fig.canvas.draw()
    cajas = [t.get_window_extent() for t in textos]
    encimadas = [(textos[i].get_text(), textos[j].get_text())
                 for i in range(len(cajas)) for j in range(i) if cajas[i].overlaps(cajas[j])]
    print(f"{nombre}, etiquetas encimadas:", encimadas or "ninguna")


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
    etiquetar(fig, ax, df, E.fmt_config_with_rank, E.FS_VALUE_DENSE, "Figura 33")
    acercar_leyenda(fig)
    T.FIG_DIR = AQUI
    T.save_fig(fig, "pareto_tradeoff_ss_lms")


def fig34_primer_frente():
    """Mismos datos y rótulos; solo se separan las etiquetas."""
    df = P.load_merged()
    sub = df[df["pareto_rank"] == 1]
    fig, ax, panel = E.make_frente_figure()
    P.zoom(ax, sub, P.XCOL, P.YCOL)
    P.add_ideal_guides(ax)
    E.style_axis_frente(ax, xlabel=E.LBL_SS_INTER_GEN, ylabel=E.LBL_LMS_INTER,
                        title=f"{P.RANK_TITLES[1]} — {len(sub)} configuraciones")
    ax.text(0.01, 0.99, ", ".join(sorted(sub["modelo"].unique())), transform=ax.transAxes,
            fontsize=E.FS_FRENTES_TICK, color=E.C_TEXT, va="top", fontweight="bold",
            bbox=dict(facecolor="white", edgecolor="none", pad=2))
    P.plot_points(ax, sub, P.XCOL, P.YCOL, label_points=False)
    # Posición de cada etiqueta respecto a su punto (en puntos tipográficos).
    izq, der = "right", "left"
    lugar = {
        "Base D+p 1%": (-24, 22, izq), "Base D+p 2%": (12, -36, der),
        "Base D+p 3%": (-6, -36, izq), "Medium D+p 1%": (-4, 32, izq),
        "Medium D+p 2%": (30, 14, der), "XL D+p 3%": (-28, -26, izq),
        "XL D+p 2%": (-6, 36, izq), "XL D+p 1%": (28, 14, der),
        "XL D 3%": (-28, 18, izq), "XL D 2%": (14, -36, der), "XL D 1%": (24, 18, der),
    }
    textos = []
    for _, f in sub.iterrows():
        nombre = E.fmt_config_short(f)
        dx, dy, ha = lugar.get(nombre, (30, 14, der))
        textos.append(ax.annotate(
            nombre, (f[P.XCOL], f[P.YCOL]), xytext=(dx, dy), textcoords="offset points",
            ha=ha, va="center", fontsize=E.FS_FRENTES_LABEL, color=E.C_TEXT, zorder=8,
            bbox=dict(E.VALUE_BBOX, boxstyle="round,pad=0.2"),
            arrowprops=dict(arrowstyle="-", color=E.C_SPINE, lw=0.9, zorder=7)))
    fig.canvas.draw()
    cajas = [t.get_bbox_patch().get_window_extent() for t in textos]
    puntos = ax.transData.transform(sub[[P.XCOL, P.YCOL]].values)
    radio = [np.sqrt(E.size_lora(v) * E.MARKER_FRENTES_SCALE / 2) * fig.dpi / 72
             for v in sub["lora_pct"]]
    malas = [textos[a].get_text() for a in range(len(cajas))
             if any(cajas[a].overlaps(cajas[b]) for b in range(len(cajas)) if b != a)
             or any(cajas[a].padded(r * 0.9).contains(*q) for q, r in zip(puntos, radio))]
    print("Figura 34, etiquetas que tapan algo:", malas or "ninguna")
    E.legend_frente_panel(panel, E.legend_family_technique() + E.legend_lora_size(), ncol=7)
    P.save(fig, AQUI / "pareto_frente1_ss_lms.png")


def colocar_etiquetas(ax, xs, ys, nombres, tam, nombre_fig):
    """Elige, entre posiciones alrededor de cada punto, las que no tapan nada."""
    fig = ax.figure
    textos = [ax.annotate(
        n, (x, y), xytext=(0, 0), textcoords="offset points", ha="center", va="center",
        fontsize=tam, color=E.C_TEXT, zorder=8,
        bbox=dict(E.VALUE_BBOX, boxstyle="round,pad=0.2"),
        arrowprops=dict(arrowstyle="-", color=E.C_SPINE, lw=0.9, zorder=7))
        for n, x, y in zip(nombres, xs, ys)]
    fig.canvas.draw()
    px = fig.dpi / 72
    pts = ax.transData.transform(np.column_stack([xs, ys]))
    tams = [t.get_bbox_patch().get_window_extent() for t in textos]
    medio = [(b.width / 2 + 2 * px, b.height / 2 + 2 * px) for b in tams]
    radio = max(np.sqrt(c.get_sizes().max()) for c in ax.collections) / 2 * px * 1.25
    marco = ax.get_window_extent()
    fijos = [ax.get_legend().get_window_extent()] + [t.get_window_extent() for t in ax.texts
                                                     if t not in textos]

    def toca(c, m, x0, y0, x1, y1):
        return c[0] - m[0] < x1 and c[0] + m[0] > x0 and c[1] - m[1] < y1 and c[1] + m[1] > y0

    def segmento(a, b):
        return a + np.linspace(0, 1, 25)[:, None] * (b - a)

    opciones = []
    for i, (p, m) in enumerate(zip(pts, medio)):
        lista = []
        for extra in (6, 16, 28, 42, 60, 80):
            for ang in np.linspace(0, 2 * np.pi, 24, endpoint=False):
                u = np.array([np.cos(ang), np.sin(ang)])
                # Distancia mínima para que la caja salga del marcador, más un margen.
                borde = min((radio + m[0]) / max(abs(u[0]), 1e-9),
                            (radio + m[1]) / max(abs(u[1]), 1e-9))
                c = p + u * (borde + extra * px)
                costo = np.hypot(*(c - p)) / (100 * px)
                if (c[0] - m[0] < marco.x0 or c[0] + m[0] > marco.x1
                        or c[1] - m[1] < marco.y0 or c[1] + m[1] > marco.y1):
                    costo += 100
                costo += 100 * sum(toca(c, m, *f.extents) for f in fijos)
                costo += 100 * sum(toca(c, m, *(q - radio), *(q + radio)) for q in pts)
                linea = segmento(p, c)
                costo += 60 * sum(np.hypot(*(linea - q).T).min() < radio * 0.8
                                  for j, q in enumerate(pts) if j != i)
                lista.append((costo, c, linea))
        opciones.append(lista)

    def choque(i, a, j, b):
        ca, cb = opciones[i][a], opciones[j][b]
        malo = 100 * (abs(ca[1][0] - cb[1][0]) < medio[i][0] + medio[j][0]
                      and abs(ca[1][1] - cb[1][1]) < medio[i][1] + medio[j][1])
        for linea, c, m in ((ca[2], cb[1], medio[j]), (cb[2], ca[1], medio[i])):
            malo += 30 * bool((np.abs(linea - c) < m).all(axis=1).any())
        return malo

    memo = {}

    def par(i, a, j, b):
        k = (i, a, j, b) if i < j else (j, b, i, a)
        if k not in memo:
            memo[k] = choque(*k)
        return memo[k]

    azar, n, mejor = np.random.default_rng(0), len(pts), (np.inf, None)
    for _ in range(12):
        sel = [min(range(len(o)), key=lambda a: o[a][0] + azar.random()) for o in opciones]
        for _ in range(30):
            antes = list(sel)
            for i in azar.permutation(n):
                sel[i] = min(range(len(opciones[i])), key=lambda a: opciones[i][a][0] + sum(
                    par(i, a, j, sel[j]) for j in range(n) if j != i))
            if sel == antes:
                break
        total = sum(opciones[i][sel[i]][0] for i in range(n)) + sum(
            par(i, sel[i], j, sel[j]) for i in range(n) for j in range(i))
        if total < mejor[0]:
            mejor = (total, list(sel))
    for i, t in enumerate(textos):
        t.set_position((opciones[i][mejor[1][i]][1] - pts[i]) / px)
    print(f"{nombre_fig}:", "ninguna etiqueta tapa nada" if mejor[0] < 10 + n
          else f"quedan choques (costo {mejor[0]:.0f})")


def fig35_pca():
    """Mismos datos; acento de "configuración" y etiquetas separadas."""
    estilo, rotular = R.style_axis, R.place_config_labels
    R.style_axis = lambda ax, **k: estilo(
        ax, **{**k, "title": k["title"].replace("configuracion", "configuración")})

    def rotular_al_final(ax, xs, ys, nombres, **_):
        # Se colocan justo antes de guardar, cuando ya existen leyenda y márgenes.
        guardar = ax.figure.savefig

        def guardar_con_etiquetas(*a, **k):
            colocar_etiquetas(ax, xs, ys, nombres, E.FS_VALUE_DENSE, "Figura 35")
            guardar(*a, **k)

        ax.margins(0.07)
        ax.set_xlim(left=min(xs) - 0.75)  # sitio para las etiquetas de la izquierda
        ax.figure.savefig = guardar_con_etiquetas

    R.place_config_labels = rotular_al_final
    with tempfile.TemporaryDirectory() as tmp:
        R.RED_DIR = Path(tmp)
        for d in ("datos", "figuras"):
            (R.RED_DIR / d).mkdir()
        R.reducir(*R.load())
        shutil.copy(R.RED_DIR / "figuras" / "pareto_pca_scatter_6d.png", AQUI)
    R.style_axis, R.place_config_labels = estilo, rotular


if __name__ == "__main__":
    fig33_proyeccion()
    fig34_primer_frente()
    fig35_pca()
