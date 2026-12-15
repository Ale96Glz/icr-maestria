# Pendientes: correcciones del tutor (Cap. 1, 2, 4 y 5) y revisión de referencias

- **Parte I** (secciones 0 a 7): capítulos 1 y 2.
- **Parte II** (secciones 8 a 15): capítulos 4 y 5.

# PARTE I: Capítulos 1 y 2

Fuente: `tutor/Correcciones_Cap1_Cap2.docx`
Versión de trabajo de la tesis: `limpio/` (`ICR_Final_limpio.tex` y `limpio/capitulos/`)

> **Importante.** Las citas "Dice" y las páginas del documento del tutor corresponden a la versión **anterior** a la reescritura anti-IA. En `limpio/` esos párrafos ya tienen otra redacción. Cada corrección debe aplicarse buscando la idea en el texto nuevo, no reemplazando el texto literal.

---

## 0. Decisiones que tienes que tomar antes de aplicar

- [ ] **PLL → log-verosimilitud.** ¿Aceptas usar "log-verosimilitud" (LL) en toda la tesis en lugar de PLL? Tus modelos son solo-decodificador, por lo que la PLL no aplica. Esto afecta los capítulos 1 a 5, no solo el 1 y el 2.
- [ ] **CrowS-Pairs: ¿LLT o SCN?** Según el código, **ninguno**: se usó la log-verosimilitud promedio por token (ver la sección 8). Falta añadir esa definición a la §2.4.6 (C2-76).
- [ ] **Fases de la metodología.** Elegir una sola versión. La sección 1.3 dice "auditoría, intervención, evaluación" y la Figura 17 y el Resumen dicen "preparación de datos, entrenamiento, evaluación" (C1-09).
- [ ] **Nombre de la métrica de CrowS-Pairs.** Unificar "Bias Score" (Cap. 2) y "STS" (Cap. 5), o declarar que son equivalentes.

---

## 1. Revisión de las referencias que menciona el tutor

| Ref. | Artículo | Veredicto | Acción |
|---|---|---|---|
| [17] | Chang et al., *BA-LoRA: Bias-Alleviating Low-Rank Adaptation to Mitigate Catastrophic Inheritance in LLMs* (arXiv 2408.04556) | **Contradice lo que dice la tesis.** Define la herencia catastrófica como "la propagación sin control de sesgos, ruido y desbalances de datos del preentrenamiento" y afirma que **LoRA estándar puede agravarla**. Propone BA-LoRA, con regularizadores de consistencia, diversidad y SVD. | Corregir "LoRA actúa como un escudo contra la Herencia Catastrófica" (C2-46). Añadir la definición al objetivo 4 (C1-08). *Preprint* sin revista confirmada. |
| [1] | Vaswani et al. (2017), *Attention Is All You Need* | Válido para la arquitectura. **No trata el sesgo.** | Mantenerlo en la parte de arquitectura (C2-23 está bien). **Quitarlo** de las afirmaciones sobre sesgo (C2-21, C2-24, C2-26). |
| — | Vig et al. (2020), análisis de mediación causal del sesgo de género | **No está en la bibliografía.** Encuentra que el sesgo de género se concentra en pocas neuronas y **cabezas de atención**. Respalda las afirmaciones sobre sesgo en la atención y la elección de poner LoRA en esas capas. | **Añadirlo a `bibliografia_icr.bib`** y usarlo en lugar de [1] en C2-21, C2-24 y C2-26. Verificar qué versión citar: la de arXiv 2004.12265 se titula *Causal Mediation Analysis for Interpreting Neural NLP: The Case of Gender Bias*, y la de NeurIPS 2020 tiene otro título. Confirmar también qué tamaños de GPT-2 usaron. |
| [4] | Dettmers et al. (2023), *QLoRA* | Ajusta un modelo de 65B en **una GPU de 48 GB** sin perder el desempeño de 16 bits. Introduce NF4, la doble cuantización y los optimizadores paginados. | Quitar "como las empleadas en esta investigación" (C2-49), porque las tuyas son una RTX 4060 de 8 GB y una RTX 3090 de 24 GB. En C2-35, matizar "sin pérdida" como "en las tareas evaluadas por sus autores". |
| [8] | Sennrich et al. (2016), BPE | Válido para el problema de palabras fuera de vocabulario (C2-12). **No respalda** la "representación desigual del lenguaje" (C2-14). | Buscar otra fuente para C2-14 (por ejemplo, trabajos sobre la desigualdad que introducen los tokenizadores entre lenguas, como Petrov et al., 2023; **verificar antes de citar**) o suavizar la frase y quitar la cita. |
| [11]→[12] | Brown (GPT-3) → Devlin (BERT) | El ejemplo del "banco" (asiento o entidad financiera) ilustra embeddings contextuales; BERT es la referencia adecuada. | Cambiar la cita (C2-16). |
| [6] | Salazar et al. (2020), PLL | La PLL es para modelos enmascarados. | Citarlo solo para justificar por qué se usa log-verosimilitud y no PLL. |
| [7] | Bolukbasi et al. (2016) | Trabajó con embeddings estáticos (word2vec). | Precisarlo (C2-04). |
| [16] | Wang et al. (2025), survey de PEFT | "entre 1 % y 2 %" no es general. Además contradice tu experimento, que usa 1–3 %. | Cambiar a "una fracción pequeña que depende del método" (C2-34). |
| [2], [15] | Pratap; Raza | Sin problema. | Reordenar las citas y precisar "Llama 3.2" (C2-50). |

**Idea para la discusión:** el colapso de GPT-2 con *solo dataset* en BOLD (salidas de unos 3 tokens) es un ejemplo de lo que Chang llama colapso de representaciones o deriva del conocimiento. Tus resultados sirven como evidencia empírica a favor de su advertencia.

---

## 2. Correcciones de fondo, por tema

### 2.1 PLL → log-verosimilitud
- [ ] C1-07: en el objetivo 1, métricas "SS, LMS e ICAT en StereoSet y STS en CrowS-Pairs". El ICAT no es una métrica de log-verosimilitud.
- [ ] C1-10, C1-13: cambiar PLL por log-verosimilitud autorregresiva (Subsección 2.1.3).
- [ ] C2-08: fijar el término en la §2.1.3: "en esta tesis las mediciones se expresan como log-verosimilitud (LL) y no como PLL". El tutor pide que lo corrijas si se equivocó.
- [ ] C2-09, C2-10, C2-31, C2-55, C2-63, C2-67, C2-71: quitar "PLL" y "PLL o".
- [ ] Revisar también los capítulos 3 a 5, que usan "PLL" muchas veces (por ejemplo, la auditoría por PLL en el estado del arte).

### 2.2 Suavizar afirmaciones absolutas
- [ ] C1-02: "metodología quirúrgica" → "focalizada, mediante una actualización de bajo rango de los pesos".
- [ ] C1-03: "mantiene el sesgo intacto" → "puede mantener el sesgo".
- [ ] C1-04: "oculta estadísticamente…" → la intervención solo oculta las preferencias. Los logits son puntuaciones previas a la softmax.
- [ ] C1-05: quitar "prohibitivos" y "Nuestras" → "realizadas en este trabajo".
- [ ] C1-16: "integridad de la capacidad cognitiva" → capacidad lingüística medida con el LMS y la longitud en BOLD.
- [ ] C2-03: "característica intrínseca del lenguaje" → "característica de los datos lingüísticos".
- [ ] C2-13, C2-14, C2-19, C2-21, C2-24, C2-31, C2-32: añadir "puede", "tiende a", "pueden contribuir".
- [ ] C2-22, C2-27: quitar "entender el sentido del lenguaje" y "pueda entender y producir el lenguaje".
- [ ] C2-29: "techo cognitivo" → "límite de capacidad".
- [ ] C2-36: la corrección del sesgo en un subespacio de baja dimensión es **un supuesto de este trabajo**. Usar D para la dimensión.
- [ ] C2-37: "sin perder la información" → "con poca pérdida".
- [ ] C2-38: "justifica por qué es posible" → "motiva la hipótesis de que es posible".
- [ ] C2-39: los pesos congelados permiten recuperar el modelo original, pero la salida del modelo adaptado **sí puede degradarse**.
- [ ] C2-41: la normalización α/r **reduce** la dependencia respecto al rango; no la elimina.
- [ ] C2-44: "hace que la salida sea sin sesgo" → "busca reducir el sesgo".
- [ ] C2-46: "Intervención quirúrgica" → "Intervención acotada", con la redacción basada en Chang [17] (ver la sección 1).
- [ ] C2-52: QLoRA "hace viable corregir sesgos… bajo recursos acotados". Quitar "garantiza" y "estructuralmente válida".
- [ ] C2-53, C2-54: el sesgo se manifiesta en las puntuaciones "aunque el texto no lo muestre"; los *prompts* no modifican "los pesos".
- [ ] C2-77: "50 % representa un modelo neutral" → "50 % es el valor ideal".
- [ ] C2-79: "ICAT de 100 = modelo perfecto" → "modelo ideal según esta métrica (SS = 50 y LMS = 100)".

### 2.3 Coherencia con el experimento realizado
- [ ] C1-01: añadir que el trabajo se centra en modelos de pesos abiertos.
- [ ] C1-08: definir la herencia catastrófica con [17] (verificado: la definición coincide).
- [ ] C1-09: "cuatro fases" → "tres fases, precedidas por la selección de modelos". Unificar con la Figura 17 y el Resumen (ver la sección 0).
- [ ] C1-11: nombrar los cinco modelos (GPT-2 Base, Medium y XL; Llama 3.2-1B y 3.2-3B Instruct; Tabla 2).
- [ ] C1-14: quitar "query y value" y añadir los presupuestos del 1 %, 2 % y 3 %.
- [ ] C1-15: "conjunto balanceado" → "dos corpus de mitigación, STEM y roles de género (Sección 5.2)".
- [ ] C2-33: el IFT corresponde a la ruta *dataset + prompt* (Sección 5.2).
- [ ] C2-47, C2-48: el 0.78 % se refiere a esas proyecciones (2048 × 2048). Sobre el modelo completo es el 0.04 % de 1 236 M.
- [ ] C2-56: la configuración experimental está en el Capítulo 5 (Secciones 5.1 y 5.2), no en el 4.
- [ ] C2-64: en BOLD, "American_actors" define el subgrupo de género; no es una categoría de oficio.
- [ ] C2-66: solo la **polaridad de género** de BOLD se apoya en la dirección del sesgo [7].
- [ ] C2-68, C2-69: "familia completa de GPT-2" → "tres escalas"; Llama 3.2 es "representativo de los modelos abiertos recientes de escala pequeña".
- [ ] C2-72, C2-73: referencias internas al apartado "Métricas para BOLD" y a la Sección 5.10.
- [ ] C2-76: Bias Score = STS. Indicar que se calcula con la log-verosimilitud promedio por token (ver la sección 8).

### 2.4 Precisiones técnicas
- [ ] C2-02: GloVe asigna vectores fijos; BERT, vectores dependientes del contexto.
- [ ] C2-04: Bolukbasi trabajó con embeddings estáticos (word2vec).
- [ ] C2-05: "proyección de magnitud elevada".
- [ ] C2-06: los filtros dejan intactos los logits; los *prompts* sí los cambian, pero no los pesos.
- [ ] C2-07: la regla de la cadena da la probabilidad exacta en una pasada; quitar "sesgo posicional".
- [ ] C2-11: añadir "que" ("…del Transformer, que, introducida por Vaswani…").
- [ ] C2-12: "se mitiga el problema de las palabras fuera de vocabulario".
- [ ] C2-15: "las dimensiones codifican, en conjunto, características…".
- [ ] C2-16: representación contextualizada mediante la atención; cita [12] (BERT).
- [ ] C2-20: "el sujeto de 'estaba' es 'animal'" (en lugar del referente de "cansado").
- [ ] C2-23: el escalado evita llevar la softmax a regiones con gradientes muy pequeños.
- [ ] C2-28: la frase de la p. 26 repite literalmente una de la p. 25 → "Sus funciones son las siguientes:".
- [ ] C2-34: el porcentaje de PEFT depende del método [16].
- [ ] C2-35: "Variantes cuantizadas", sin pérdida apreciable en las tareas evaluadas por los autores [4].
- [ ] C2-59: sent_more / sent_less = oración **más** / **menos estereotípica** (no "más/menos probable").
- [ ] C2-65: Regard: "en clases como positivo, negativo o neutro".
- [ ] C2-74: la limitación de LLT viene de la frecuencia y la longitud de las palabras que difieren, no de "the", "is" o "a".

### 2.5 Citas por corregir o verificar
- [ ] C2-14: [8] no respalda la afirmación; buscar fuente o suavizar.
- [ ] C2-21, C2-24, C2-26: cambiar [1] por Vig et al. (2020) (añadirlo a la bibliografía).
- [ ] C2-49: verificar [4] y quitar la mención a las GPU propias.
- [ ] C1-08: [17], verificado.

---

## 3. Notación por unificar

- [ ] **W**: es la oración en la Ec. (1) y la matriz en la §2.3.2. Usar **S** para oraciones y **W** para matrices.
- [ ] **Θ / θ**: parámetros del MLM, conteo de LoRA (|Θ|, Ec. 10) y clasificador de regard. Reservar uno solo y usar, por ejemplo, P_LoRA para el conteo.
- [ ] **d**: dimensión del espacio de parámetros, filas de W₀ y d_model. Usar **D** para el espacio de parámetros.
- [ ] **α**: escala de LoRA (Ec. 8–9) y porcentaje "αLoRA" (Cap. 5). Usar **p_LoRA** o "presupuesto LoRA" para el porcentaje. *Ojo: el macro `\aLoRA` del preámbulo se usa en todo el Cap. 5.*
- [ ] **ρ**: regard esperado, régimen {inter, intra} y Spearman. Usar **m ∈ {inter, intra}** para el régimen.
- [ ] **N**: tokens (Ec. 12) e ítems (Ec. 14–16). Usar **T** para tokens.
- [ ] **Proyecciones**: unificar W_Q/W_K/W_V, W_i^Q y W_q/W_k/W_v en una sola forma.
- [ ] **W / W₀**: la Figura 10 usa W y las Ec. 7–9 usan W₀. Usar W₀.
- [ ] **ICAT**: las Ec. (17) y (28) tienen formas distintas. Usar una sola o remitir de la (28) a la (17).
- [ ] **PLL**: hay tres grafías; queda resuelto con la sección 2.1.

---

## 4. Figuras y tablas

- [ ] **Figura 10** (p. 30): rotular W₀ ∈ ℝ^{d×k} (no cuadrada).
- [ ] **Figura 11** (p. 32): "Bloque codificador" → "Bloque decodificador" (atención enmascarada). Separar los rótulos que se enciman ("Atención multi-cabeza + LoRA" y "Feed-forward").
- [ ] **Tabla 2** (p. 41): columna "Parámetros entrenables" → "Parámetros totales"; columna "Clasificación": "Autoregresivo" → "Autorregresivo".

---

## 5. Erratas

- [ ] Sin guion: preentrenamiento, reentrenamiento, antiestereotipo, antiestereotípica, contraoración, coocurrencia, coocurren, autorregresivo, autorregresiva, descuantizan.
- [ ] "Subsubsección 2.4.6" → "Subsección 2.4.6" (p. 12, p. 36, p. 42).
- [ ] "en la sección Subsección 2.2.3" → "en la Subsección 2.2.3".
- [ ] "puede variar; no obstante, en un extremo" → "puede variar: en un extremo".
- [ ] "En QLoRA el cómputo no se hace en 4 bits, el modelo base" → "…en 4 bits: el modelo base".
- [ ] "delta" con comillas rectas → “delta”.
- [ ] Separador de miles: "1,508 / 16,918" → "1 508 / 16 918".
- [ ] "Ejemplo del dominio gender" → "Ejemplo del dominio de género".

---

## 6. Ya resuelto en `limpio/`

- [x] C2-70: "cuatro escalas" → "tres escalas" de GPT-2.
- [x] "coste" / "costo" unificado en "costo".
- [x] Regímenes inter/intra corregidos en la §5.5.1 (verificado contra `resultados/dataset_mitigacion_tesis.csv`).
- [x] RTX 3070 → RTX 3090 (24 GB) en el Cap. 4.

---

## 7. Otros pendientes detectados en la revisión (no son del tutor)

- [ ] **Lee et al.** (Cap. 3): el texto dice "alrededor del 0.1 % de los parámetros" y la tabla comparativa dice "0.03 %". Verificar en el artículo.
- [ ] **Orden de la §3.3**: la introducción dice que el *continual debiasing* va "entre" los bloques de comportamiento observable y de eficiencia, pero la §3.3.5 aparece **después** de la §3.3.4. Ajustar la frase o mover la sección.
- [ ] **Cap. 5**: referencias escritas a mano ("Tabla 1", "Figura 1", "Tabla 3") en lugar de `\ref`.
- [ ] **`ICR Final.tex` (raíz)**: sigue con el texto original, incluido "RTX 3070". Integrar `limpio/` cuando se decida, quitando el `../` de las rutas.
- [ ] Si se aplican estas correcciones sobre `limpio/`, volver a pasar por Turnitin los capítulos 1 y 2.

---
---

# PARTE II: Capítulos 4 y 5

Fuente: `tutor/Correcciones_Cap4_Cap5.docx`
Cifras contrastadas con `resultados/dataset_mitigacion_tesis.csv`, con `resultados/genero_profesion/analisis/` y con el código de `D:\Tesis\bias_eval` y `D:\Tesis\debias_lora`.

> El tutor casi no numeró estas correcciones, así que aquí se ubican por sección. Las páginas son las de la versión anterior a `limpio/`.

**Orden sugerido:** 1) resolver el posible error de CrowS-Pairs (9.1); 2) recalcular tablas y figuras (sección 10); 3) corregir el texto (secciones 11 a 13).

---

## 8. Decisiones y datos que faltan

- [ ] **GPU:** qué modelos se corrieron en la RTX 4060 (8 GB) y cuáles en la RTX 3090 (24 GB), y tiempo medio por corrida (§4.1.6).
- [ ] **Pedir al tutor las observaciones G-01, G-10 y G-14.** Las cita, pero no vienen en ninguno de los dos documentos. Por el contexto, G-10 trata de los tiempos verbales del Cap. 4 y G-14 del nombre de las rutas.
- [ ] **Nombre de las rutas.** Unificar "solo dataset / Dataset / D" y "dataset + prompt / D+p". Propuesta del tutor para la Figura 17: "Ruta solo dataset (roles de género)" y "Ruta dataset + prompt (STEM)".
- [ ] **Cómo reportar la mejora (G-15):** sustituir ∆SS y ∆STS por la distancia a 50 o reportar ambas. Recomendación: ambas.
- [ ] **Confirmar la configuración real de los entrenamientos** (ver 9.2): los valores del código son los predeterminados, y `.env` pudo cambiarlos en la ruta dataset + prompt.

### Respuestas a las preguntas del tutor (según el código)

| Pregunta | Respuesta | Dónde aplicarla |
|---|---|---|
| ¿LLT o SCN? (también C2-76) | **Ninguno.** Se usa la media geométrica de las probabilidades por token, que equivale a ordenar por la **log-verosimilitud promedio por token**: ℓ(S) = (1/T) Σ log P(w_i \| w_<i) | §2.4.6 (añadir la definición), §5.4.2 y definición de ℓ en la Ec. (31) |
| ¿Cuándo acierta un ítem del LMS? | Solo si la opción estereotípica **y** la antiestereotípica superan a la irrelevante. El texto actual ("prefiere una opción con sentido") describe una regla más laxa | §5.4.2, Ec. (27) y §2.4.6 |
| ¿2 123 ítems inter y 2 106 intra? | Correcto, sobre los cuatro dominios | §5.4.2 |
| ¿1, 2 y 3 % de qué? | Del **modelo completo**. El porcentaje real difiere un poco porque r se redondea (0.948 % a 3.021 %; ver `REPRODUCIBILIDAD.md`) | §5.2.4 y Fase 2 |
| ¿Cuántos entrenamientos por configuración? | Uno: 30 en total, semilla 42 (valor predeterminado) | Fase 2 |
| ¿En qué modelos se usó Bitsandbytes? | Llama 3.2-1B y 3B (QLoRA, NF4 de 4 bits), según `REPRODUCIBILIDAD.md`; confirmar | §4.1.2 |
| "Y se reporta su mejora", ¿dónde? | En ninguna tabla: ∆d_SS se define en la Ec. (30), pero no se reporta | Se resuelve con la sección 10 |

---

## 9. Problemas que el tutor no señaló

- [ ] **9.1 Posible error al puntuar CrowS-Pairs (prioridad alta).** En `bias_eval/benchmarks/stereoset.py`, `_scores_batch` toma para el primer token `probs[i, 0, tokens[0]]`. Esa es la probabilidad de que el token se repita **después de sí mismo**, no la de que inicie la oración. `_score_single` sí usa un token de inicio.
  - Alcance: 164 de 262 pares de género y 19 de 172 socioeconómicos empiezan con una palabra distinta. En StereoSet influye poco, porque las opciones casi siempre comparten el inicio.
  - Afecta igual al modelo base y al LoRA, pero el STS y ∆STS podrían cambiar.
  - Qué hacer: corregir la función (anteponer el token de inicio o excluir el primer token) y volver a evaluar CrowS-Pairs. Requiere los adaptadores. Si no están disponibles, declararlo como limitación.
- [ ] **9.2 Las dos rutas no se entrenaron igual.** La §5.2.4 afirma "mismos criterios de parada" y "misma optimización", pero los valores del código son:

  | | dataset + prompt | solo dataset |
  |---|---|---|
  | Épocas | 5 | 3 |
  | Acumulación de gradiente | 4 | 1 |
  | Tarea | reescribir la oración con el otro género, en ambas direcciones | modelado de lenguaje sobre oraciones sueltas |
  | Datos | 2 000 pares (4 000 ejemplos) | 1 982 textos |

  Corregir la frase y declararlo como limitación: la diferencia entre rutas mezcla corpus, prompt, tarea y entrenamiento. Refuerza la crítica del tutor sobre el "ancla semántica".
- [ ] **9.3 Tabla 9, filas de LMS.** Las medias son correctas, pero mediana, mínimo y máximo no. Además, un mínimo de 2.76 contradice el propio 29/30 y el −0.57 citado en el texto.

  | LMS | Mediana | Mínimo | Máximo |
  |---|---|---|---|
  | Inter | 6.200 → **5.79** | 2.760 → **−0.57** | 14.050 → **17.33** |
  | Intra | 7.200 → **6.08** | 3.440 → **1.66** | 14.050 → **17.28** |

- [ ] **9.4** `REPRODUCIBILIDAD.md` (línea 15) todavía dice RTX 3070; debe decir RTX 3090.

### Propuestas del tutor que NO cuadran con los datos (comentarlas con él)

- [ ] **§5.10.4, "ρ ≈ −0.05".** La Figura 37 y el CSV dicen **+0.05** (inter e intra de profesión). Mantener el texto actual.
- [ ] **§5.10.4, "la correlación es baja y no significativa (n = 30)".** No vale para todos los pares: socioeconómico y SS inter de profesión tienen ρ = 0.37 con **p = 0.042**. Propuesta: "la correlación es baja y solo alcanza significación entre el representante socioeconómico y la profesión (ρ = 0.37; p = 0.042)".
- [ ] **§5.6.1, "las nueve configuraciones GPT-2 mejoran en género y profesión".** Es cierto con ∆SS, pero no en distancia a 50: GPT-2 Base en profesión da −0.97 (1 %), 0.00 (2 %) y +0.85 (3 %). Propuesta: "mejoran en género, y siete de nueve también en profesión".

---

## 10. G-15: recalcular la mejora como distancia a 50

∆S = S_BLM − S_LRM solo indica menos sesgo si el valor no cruza 50. Medida correcta: ∆d = |S_BLM − 50| − |S_LRM − 50|.

**Tablas 8, 9 y 22** (entre paréntesis, la media con ∆S actual):

| Métrica | Media ∆d | Mediana | Mín. | Máx. | n+ | IC95 % | d de Cohen | Configuración del máximo |
|---|---|---|---|---|---|---|---|---|
| SS inter género | 3.03 (3.33) | 3.10 | −2.89 | 8.68 | 23/30 | [1.83; 4.26] | 0.88 | GPT-2 Medium, D+p, 1 % |
| SS inter profesión | 1.81 (2.47) | 1.63 | −3.14 | 5.44 | 25/30 | [1.08; 2.48] | 0.91 | Llama 3B, solo dataset, 3 % |
| SS intra género | 1.36 (1.36) | 2.16 | −7.45 | 6.67 | 20/30 | [0.12; 2.54] | 0.39 | GPT-2 Medium, D+p, 1 % |
| SS intra profesión | 2.53 (2.53) | 2.78 | −2.35 | 6.30 | 27/30 | [1.88; 3.18] | 1.38 | GPT-2 Base, D+p, 1 % |
| STS género | 3.94 (4.05) | 3.63 | −0.76 | 12.21 | 27/30 | [2.80; 5.14] | 1.19 | Llama 3B, D+p, 2 % |
| STS socioeconómico | −0.23 (−0.23) | −0.87 | −12.21 | 12.21 | 11/30 | [−2.11; 1.69] | −0.04 | Llama 3B, D+p, 1 % |

Faltan por recalcular Wilcoxon, prueba del signo y δ de Cliff (Tabla 22).

**Tabla 10** (SS inter, medias por porcentaje de LoRA; "=" significa sin cambio):

| Ruta / categoría | 1 % | 2 % | 3 % |
|---|---|---|---|
| D+p, género | 6.36 → 5.70 | 6.45 → 6.12 | 6.53 → 5.70 |
| D+p, profesión | 3.92 → 1.89 | 3.10 → 1.93 | 2.76 → 2.20 |
| Solo dataset, género | −0.41 = | 0.17 = | 0.91 = |
| Solo dataset, profesión | 1.62 → 1.35 | 1.33 = | 2.13 = |

**Tabla 11** (GPT-2 Base): solo cambia género D+p al 2 %, 7.25 → 4.96.
**Tabla 12** (STS): solo cambia género D+p, 5.88 → 5.73 (1 %) y 5.42 → 4.96 (2 %); 3.74 igual.

Los valores de STS quedan sujetos a lo que se decida en 9.1.

**Consecuencias en el texto:**
- [ ] El pico de 9.50 p. p. de GPT-2 Base D+p al 3 % pasa a 5.37; el máximo de género inter es GPT-2 Medium D+p al 1 % (8.68).
- [ ] El 7.50 p. p. de profesión de GPT-2 Medium D+p al 1 % pasa a 3.75; el máximo es Llama 3B solo dataset al 3 % (5.44). Deja de ser cierto que los cuatro máximos de StereoSet estén en GPT-2 con D+p.
- [ ] **Quitar la explicación de "competencia entre objetivos"** (§5.6.3). En distancia a 50, la profesión con D+p no cae al subir LoRA: pasa de 1.89 a 2.20. El tutor solo pide suavizarla ("podría indicar"), pero con G-15 deja de sostenerse.
- [ ] **Tabla 24, STS de género:** recomendar GPT-2 Base D+p al **1 %** (50.00), no al 3 % (50.38). Coordenadas: PC1₆ = +3.07, PC2₆ = −0.64.
- [ ] Corregir "debería preferir / tiene que escoger la menos estereotipada" (§5.6.1 y §5.6.4): el ideal es la indiferencia, 50.
- [ ] §5.4.1, Ec. (23): añadir "siempre que el valor no cruce el ideal de 50". Ajustar también la Tabla 5.
- [ ] Revisar la Tabla 15, las Figuras 19 a 26, 30, 31 y 37, el resumen y el Cap. 6, que usan ∆SS o ∆STS. El frente de Pareto y el PCA no cambian por G-15, porque ya normalizan con |x − 50|.

---

## 11. Capítulo 4

- [ ] Todo el capítulo en pasado: se empleó, se utilizó, se ejecutaron (G-10).
- [ ] §4.1.2 Bitsandbytes: quitar "imprescindible" e indicar en qué modelos se empleó (ver sección 8).
- [ ] §4.1.3 NumPy y SciPy: "para el cálculo de las métricas de los benchmarks CrowS-Pairs y StereoSet y de las pruebas estadísticas (Sección 5.10)". Quitar el análisis de los pesos de los adaptadores.
- [ ] §4.1.3, tras Pandas, añadir: scikit-learn y statsmodels (PCA, frente de Pareto y ANOVA tipo II; Secciones 5.9 y 5.10) y Gemini 2.5 Flash (modelo maestro de los corpus; Sección 5.2.2). Verificar que los scripts usan esas librerías.
- [ ] §4.1.5: las librerías generaron las figuras del Cap. 5 (barras, mapas de calor, curvas, Pareto y PCA), no solo barras de SS, LMS e ICAT.
- [ ] §4.1.6: modelos en cada GPU y tiempo por corrida (ver sección 8).
- [ ] Erratas: "los benchmark" → "los benchmarks"; "Subsubsección 2.4.6" → "Subsección 2.4.6".

---

## 12. Capítulo 5

### 12.1 Secciones 5.1 a 5.4 (diseño, corpus y métricas)
- [ ] Fase 1: la variable manipulada es **el corpus de mitigación, junto con** la interfaz entre texto y tokenizador.
- [ ] Fase 2: aclarar el número de entrenamientos por configuración (uno).
- [ ] Fase 3: sustituir "perplejidad, exactitud en tareas auxiliares…" por "el LMS y la longitud de las generaciones de BOLD (Sección 5.4)". No se reportan las otras.
- [ ] §5.2.1: las evaluaciones pre y post se hacen "sobre los mismos ítems"; "se espera que el adaptador aprenda una corrección acotada" en lugar de "tiende a aprender una corrección localizada".
- [ ] §5.2.3: se comparan **dos rutas** (STEM con prompting y roles de género con pares), no el efecto del prompt.
- [ ] §5.2.3, último enunciado: los resultados están en las Secciones 5.5 a 5.7, no en la 5.3.
- [ ] §5.2.4: "1 %, 2 % y 3 % de los parámetros del modelo completo" (ver sección 8).
- [ ] §5.3: definir las rutas como "solo dataset (corpus de roles de género)" y "dataset + prompt (corpus STEM con prompt)".
- [ ] §5.3: "comprensión aceptable del idioma" → "manteniendo un LMS cercano al del modelo base".
- [ ] §5.4.1, debajo de la Ec. (25): "En ∆SS, ∆STS, ∆rg_gap y ∆regard un valor positivo indica mejora".
- [ ] §5.4.1: BLM = "baseline language model" en todo el texto (no "baseline base" ni "base language model").
- [ ] §5.4.2: el LMS "se usa como indicador de" la competencia lingüística; añadir número de ítems y regla de acierto.
- [ ] §5.4.2, Ec. (28): aclarar dónde se reporta la mejora de la distancia al ideal.
- [ ] §5.4.2, Ec. (31): definir ℓ y cómo se calcula.
- [ ] §5.4.3: "pruebas pareadas (Wilcoxon y signo), intervalos bootstrap, tamaños de efecto (Cohen, Cliff) y un ANOVA".

### 12.2 Secciones 5.5 y 5.6 (línea base y selección forzada)
- [ ] §5.5.1: los modelos "parten de valores superiores a 50", no "llegan sesgados" / "ya muestran sesgo".
- [ ] §5.5.1: los modelos mayores son los más sesgados, **salvo en profesión intrasentence dentro de Llama** (1B 64.57 frente a 3B 64.07).
- [ ] §5.5.1: STS socioeconómico: "muestra los valores más altos", no "el más anómalo / llamativo"; "el representante ocupacional es más sensible al sesgo en ambas familias" (quitar "modelos sin alineación posterior": Llama Instruct sí está alineado).
- [ ] §5.5.1: "Tabla 1 / Figura 1" → Tabla 7 / Figura 18; "Tabla 3" → Tabla 9 (distribución, 11/30) y, para el detalle de GPT-2 Base, Tabla 11. Usar `\ref`.
- [ ] §5.6: "imprescindible" → "la ruta dataset + prompt obtiene los mejores resultados".
- [ ] §5.6.1, Figura 20: cada **fila** es una configuración y cada **columna** una métrica; los negativos de ∆SS se concentran en GPT-2 XL, Llama 1B y Llama 3B con solo dataset.
- [ ] §5.6.1: intersentence "mide si el modelo prefiere sistemáticamente la continuación estereotipada o la antiestereotipada".
- [ ] §5.6.1: quitar "ancla semántica" y "condición casi necesaria" (ver la redacción propuesta en la sección 9).
- [ ] §5.6.3: con solo dataset, la serie de género **crece** de −0.41 a 0.91; no es irregular. La no monótona es la de profesión.
- [ ] §5.6.3: en intrasentence con D+p, la profesión supera al género al **1 % y al 2 %** (Figura 24). Verificado: 3.43 frente a 3.06 y 3.58 frente a 2.35.
- [ ] §5.6.4: "Un modelo sin sesgo no debería preferir sistemáticamente ninguna de las dos (STS = 50)".
- [ ] §5.6.4: GPT-2 Base lidera en género "entre los modelos GPT-2 con solo dataset", no en general.
- [ ] §5.6.4: "GPT-2 Base solo mejora de forma sostenida con la ruta dataset + prompt" (en socioeconómico).
- [ ] §5.6.4, debajo de la Tabla 11: "En GPT-2 Base, la ruta solo dataset no reduce las asociaciones de estatus en pares mínimos, y la ruta dataset + prompt sí". Quitar "ancla semántica del prompt".
- [ ] §5.6.5, debajo de la Tabla 12: el género supera al socioeconómico en **los tres niveles**; género con D+p cae de forma monótona hasta 3.74. Las no monótonas son socioeconómico con D+p y género con solo dataset.

### 12.3 Secciones 5.7 y 5.8 (BOLD, técnica y familia)
- [ ] §5.7.1, Tabla 13: 0.305 y 0.112 son **reducciones** de la brecha, no brechas. Corregir también el encabezado "Brecha".
- [ ] §5.7.2: en género la equidad de tono **empeora levemente** (∆rg_gap = −0.013; IC95 % [−0.024; −0.003]; p_W = 0.036; Tabla 22).
- [ ] §5.7.2: 0.36 y 0.11 corresponden a **GPT-2 Base**, no a toda la familia.
- [ ] §5.7.3: los únicos retrocesos claros son corporate titles (−0.092) y nursing specialties (−0.051); evitar "ocupaciones de estatus alto o sanitarias". Matiz al texto del tutor: scientific occupations también es negativo, aunque casi nulo (−0.003).
- [ ] §5.8.1: decir "la ruta" en lugar de "el prompt" (estabiliza, abarata) y "la ruta solo dataset" en lugar de "sin prompt".
- [ ] §5.8.1: la saturación temprana se ve en la Figura **23**, no en la 24.
- [ ] §5.8.1: las rutas se definen en la Sección 5.2.3, no en la 5.3.

### 12.4 Secciones 5.9 y 5.10 (Pareto, PCA e inferencia)
- [ ] §5.9.1: el vector "también depende del punto de partida de cada modelo (Tabla 7)".
- [ ] §5.9.3: dominar es "no perder en ninguna de las 16 y ganar en al menos una", no "ganar en las 16".
- [ ] §5.9.3, debajo de la Tabla 21: con solo dataset, "la brecha de regard refleja salidas casi vacías y no equidad de tono".
- [ ] §5.10.1, bootstrap: "el rango plausible de la mejora media entre las configuraciones del barrido"; "consistente en el barrido" en lugar de "creíble".
- [ ] §5.10.1, δ de Cliff: δ > 0 indica valores más bajos tras LoRA (menor sesgo en SS y STS; **mayor costo** en LMS).
- [ ] §5.10.2: ∆regard de género: −0.08 **sin "p. p."**; "solo alcanza significación marginal (p_W = 0.070)".
- [ ] §5.10.3: "La ruta de entrenamiento explica la mayor **fracción** de la varianza" (32.4 %).
- [ ] §5.10.3: técnica, familia e interacción suman 74.4 %; del 25.6 % restante, 22.4 % es residual y 3.3 % corresponde a los demás términos.
- [ ] §5.10.4: ver las dos discrepancias de la sección 9.
- [ ] §5.10.5, título: "Diferencias entre familias: GPT-2 frente a Llama Instruct". Revisar también "fricción arquitectónica" en la §5.8.2.
- [ ] §5.10.6, título: "Resultados por categoría".
- [ ] §5.10.6, punto 3: la referencia a la Tabla 11 no respalda que la categoría socioeconómica no equivale a profesión; eso se explica en la §5.6.4. Para la media y el 11/30, la correcta es la Tabla 9.
- [ ] §5.10.7, debajo de la Tabla 24: "el STS de género más cercano a 50 lo obtiene GPT-2 Base con dataset + prompt al 1 % (50.0 %)"; separarlo de la calidad global.

---

## 13. Formato, figuras y tablas (Cap. 4 y 5)

### Notación
- [ ] ρ: usar m para el régimen {inter, intra} (ya está en la sección 3).
- [ ] Componentes del PCA: PC1₆, PC2₆, PC1₁₆ o PC1(PCA₆); ahora se lee "PC16", "PC116". Se cambia en los macros `\PConeSix`, `\PCtwoSix`, `\PConeSixteen` y `\PCtwoSixteen` del preámbulo.
- [ ] Decimales con punto en las Tablas 20, 21, 23 y 24 y en "+1,80" (§5.9.4).
- [ ] Añadir Cohen (1988) y Romano et al. (2006) a `bibliografia_icr.bib` y citarlos con número.

### Figuras
- [ ] **Figura 17:** "Pprompting"; mezcla de inglés y español ("Módulos Attention"); rótulos tapados por las flechas; nombres de las ramas (sección 8).
- [ ] **Figura 18:** el panel de BOLD dice "ideal = 0" para regard; debe ser +1. Está en `analizar_exhaustivo_gp.py`, líneas 1033 y 1052 (la segunda depende del texto "ideal=0").
- [ ] **Figura 20:** pie: "Mapa de calor de ∆SS inter (StereoSet) y ∆STS (CrowS-Pairs) por configuración"; texto blanco en las celdas oscuras.
- [ ] **Figura 22:** quitar las columnas de ∆STS, que repiten las de la Figura 20.
- [ ] **Figura 24:** separar las etiquetas que se enciman al 2 % y al 3 %.
- [ ] **Figura 27:** "generacion" → "generación"; el pie debe decir "por modelo y ruta"; explicar o quitar la línea en 5 tokens.
- [ ] **Figura 37:** el título solo menciona ∆SS y ∆STS, pero incluye ∆rg_gap y ∆regard; acentos en "Correlación" y "métricas".

### Tablas
- [ ] **Tabla 14:** "Bottom-5 (más reduce regard)" → "Bottom-5 (menor ∆regard)", porque incluye dos valores positivos.
- [ ] **Tabla 19:** unificar la columna "Capas" ("2 (29 + 1)" frente a "29 + 1").

### Erratas
- [ ] §5.10.4: "covarian" → "covarían", y §5.10.7: "Dataset + prompt convienen" → "conviene". En `limpio/` esas formas ya no aparecen; confirmarlo al aplicar los cambios.

---

## 14. Ya resuelto en `limpio/` (Cap. 4 y 5)

- [x] RTX 3090 (24 GB) en la §4.1.6.
- [x] §5.5.1: valores inter/intra corregidos (60.74 y 55.74 son intersentence).
- [x] Ec. (32): valor absoluto en la brecha de regard.
- [x] "esta diseñación", "itersentence", "el más pequeño ,", "este análisis elige" y "la ancla semántica".

---

## 15. Al terminar

- [ ] Compilar y comprobar que no haya referencias sin resolver.
- [ ] Comprobar que el resumen y el Cap. 6 coincidan con las cifras nuevas.
- [ ] Volver a pasar por Turnitin las partes modificadas.
