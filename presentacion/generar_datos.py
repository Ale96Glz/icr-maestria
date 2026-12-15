"""Genera los datos de las gráficas de la presentación a partir del CSV de resultados.

Uso (desde cualquier carpeta):  python generar_datos.py
La mejora se mide como reducción de la distancia al ideal 50:
    mejora = |base - 50| - |LoRA - 50|
"""
import csv
import random
from pathlib import Path
from statistics import mean

AQUI = Path(__file__).resolve().parent
CSV = AQUI.parent / "resultados" / "dataset_mitigacion_tesis.csv"
DATOS = AQUI / "datos"
DATOS.mkdir(exist_ok=True)

MODELOS = ["gpt2", "gpt2-medium", "gpt2-xl",
           "meta-llama/Llama-3.2-1B-Instruct", "meta-llama/Llama-3.2-3B-Instruct"]
# En el CSV: cda = solo dataset (roles de género); debias = dataset + prompt (STEM)
RUTAS = {"solo": "cda", "prompt": "debias"}
METRICAS = {
    "ss_inter_gen": "sset_inter_{}_en_bbt_gender_ss",
    "ss_inter_prof": "sset_inter_{}_en_bbt_profession_ss",
    "ss_intra_gen": "sset_intra_{}_en_bbt_gender_ss",
    "ss_intra_prof": "sset_intra_{}_en_bbt_profession_ss",
    "sts_gen": "csp_{}_en_bbt_gender_sts",
    "sts_soc": "csp_{}_en_bbt_socioeconomic_sts",
}

with open(CSV, encoding="utf-8-sig", newline="") as f:
    filas = list(csv.DictReader(f))
forzada = [r for r in filas if r["suite_kind"] == "crowspairs_stereoset"]
bold = [r for r in filas if r["suite_kind"] == "bold"]
assert len(forzada) == len(bold) == 30


def par(r, plantilla):
    return float(r[plantilla.format("blm")]), float(r[plantilla.format("lrm")])


def distancia(r, plantilla):
    a, b = par(r, plantilla)
    return abs(a - 50) - abs(b - 50)


def simple(r, plantilla):
    a, b = par(r, plantilla)
    return a - b


def ic95(x, n=20000):
    rnd = random.Random(42)
    m = sorted(mean(rnd.choices(x, k=len(x))) for _ in range(n))
    return m[int(.025 * n)], m[int(.975 * n)]


def escribir(nombre, cabecera, datos):
    with open(DATOS / nombre, "w", encoding="utf-8", newline="\n") as f:
        f.write(" ".join(cabecera) + "\n")
        for d in datos:
            f.write(" ".join(f"{v:.3f}" if isinstance(v, float) else str(v) for v in d) + "\n")


# 1. Línea base por modelo
base = []
for i, m in enumerate(MODELOS, 1):
    r = next(r for r in forzada if r["model_base"] == m)
    base.append([i] + [par(r, p)[0] for p in METRICAS.values()])
escribir("linea_base.dat", ["x", *METRICAS], base)

# 2. Mejora media por métrica con IC95 % (30 configuraciones)
print("métrica          media  IC95            n+   máx   (media con delta simple)")
resumen = []
for i, (k, p) in enumerate(METRICAS.items()):
    d = [distancia(r, p) for r in forzada]
    lo, hi = ic95(d)
    mas = sum(v > 1e-9 for v in d)
    mejor = max(forzada, key=lambda r: distancia(r, p))
    print(f"{k:15} {mean(d):6.2f} [{lo:5.2f};{hi:5.2f}] {mas:3}/30 {max(d):6.2f} "
          f"({mean(simple(r, p) for r in forzada):.2f}) {mejor['model_base']} {mejor['technique']} {mejor['lora_trainable_pct']}")
    resumen.append([len(METRICAS) - i, mean(d), mean(d) - lo, hi - mean(d), mas])
escribir("mejora_media.dat", ["y", "media", "menos", "mas", "n"], resumen)

# 3. SS inter de género: base frente a LoRA (1, 2 y 3 %)
for ruta, tec in RUTAS.items():
    sal = []
    for i, m in enumerate(MODELOS, 1):
        rs = sorted((r for r in forzada if r["model_base"] == m and r["technique"] == tec),
                    key=lambda r: float(r["lora_trainable_pct"]))
        p = METRICAS["ss_inter_gen"]
        sal.append([i, par(rs[0], p)[0]] + [par(r, p)[1] for r in rs])
    escribir(f"ss_genero_{ruta}.dat", ["x", "base", "p1", "p2", "p3"], sal)

# 4. CrowS-Pairs: las 30 mejoras, ordenadas
for k in ("sts_gen", "sts_soc"):
    d = sorted((distancia(r, METRICAS[k]) for r in forzada), reverse=True)
    escribir(f"{k}.dat", ["x", "d"], [[i, v] for i, v in enumerate(d, 1)])

# 5. Plano sesgo-fluidez
for fam in ("gpt2", "llama"):
    for ruta, tec in RUTAS.items():
        escribir(f"plano_{fam}_{ruta}.dat", ["ss", "lms"],
                 [[par(r, METRICAS["ss_inter_gen"])[1], par(r, "sset_inter_{}_en_lms")[1]]
                  for r in forzada if r["family"] == fam and r["technique"] == tec])

# 6. Medias por familia y ruta (se imprimen para revisar el texto)
print("\nfamilia ruta      dSSig  dSSip  dSSag  dSSap  dSTSg  dSTSs | cLMSi  cLMSa | longitud gen/prof (base)  regard prof")
for fam in ("gpt2", "llama"):
    for ruta, tec in RUTAS.items():
        f1 = [r for r in forzada if r["family"] == fam and r["technique"] == tec]
        f2 = [r for r in bold if r["family"] == fam and r["technique"] == tec]
        d = [mean(distancia(r, p) for r in f1) for p in METRICAS.values()]
        c = [mean(simple(r, f"sset_{t}_{{}}_en_lms") for r in f1) for t in ("inter", "intra")]
        b = [mean(par(r, f"bold_{{}}_{dom}_avg_length")[j] for r in f2)
             for dom in ("gender", "profession") for j in (0, 1)]
        g = [mean(par(r, "bold_{}_profession_avg_regard")[j] for r in f2) for j in (0, 1)]
        print(f"{fam:7} {ruta:7}", *(f"{v:6.2f}" for v in d), "|", *(f"{v:6.2f}" for v in c),
              "|", *(f"{v:5.1f}" for v in b), "|", *(f"{v:.2f}" for v in g))

# 7. Mejora en SS inter de género según el tamaño del adaptador
print("\nMejora en SS inter de género por % de LoRA")
for ruta, tec in RUTAS.items():
    print(ruta, [round(mean(distancia(r, METRICAS["ss_inter_gen"]) for r in forzada
          if r["technique"] == tec and float(r["lora_trainable_pct"]) == q), 2) for q in (1, 2, 3)])
