# Pendientes: correcciones del tutor (Cap. 1, 2, 4 y 5) y revisión de referencias

- **Parte I** (secciones 0 a 7): capítulos 1 y 2.
- **Parte II** (secciones 8 a 15): capítulos 4 y 5.

# PARTE I: Capítulos 1 y 2

Fuente: `tutor/Correcciones_Cap1_Cap2.docx`
Versión de trabajo de la tesis: `limpio/` (`ICR_Final_limpio.tex` y `limpio/capitulos/`)

> **Importante.** Las citas "Dice" y las páginas del documento del tutor corresponden a la versión **anterior** a la reescritura anti-IA. En `limpio/` esos párrafos ya tienen otra redacción. Cada corrección debe aplicarse buscando la idea en el texto nuevo, no reemplazando el texto literal.

---

## 0. Decisiones que tienes que tomar antes de aplicar

- [x] **PLL → log-verosimilitud.** ¿Aceptas usar "log-verosimilitud" (LL) en toda la tesis en lugar de PLL? Tus modelos son solo-decodificador, por lo que la PLL no aplica. Esto afecta los capítulos 1 a 5, no solo el 1 y el 2. *(Aplicado el 20 de diciembre de 2026.)*
- [x] **CrowS-Pairs: ¿LLT o SCN?** Según el código, **ninguno**: se usó la log-verosimilitud promedio por token (ver la sección 8). Falta añadir esa definición a la §2.4.6 (C2-76). *(Aplicado el 20 de diciembre de 2026: la §2.4.6 dice ahora que el Bias Score se calculó con ℓ(S) = LLT(S)/T.)*
- [x] **Fases de la metodología.** Elegir una sola versión. La sección 1.3 dice "auditoría, intervención, evaluación" y la Figura 17 y el Resumen dicen "preparación de datos, entrenamiento, evaluación" (C1-09). *(Aplicado el 17 de diciembre de 2026: el Cap. 1 usa las fases de la Figura 17, el Resumen y el Cap. 5.)*
- [x] **Nombre de la métrica de CrowS-Pairs.** Unificar "Bias Score" (Cap. 2) y "STS" (Cap. 5), o declarar que son equivalentes. *(Aplicado el 20 de diciembre de 2026: se conserva la sigla STS y en el Cap. 5 se llama Bias Score de CrowS-Pairs, para no confundirla con el SS de StereoSet.)*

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
- [x] C1-07: en el objetivo 1, métricas "SS, LMS e ICAT en StereoSet y STS en CrowS-Pairs". El ICAT no es una métrica de log-verosimilitud. *(Aplicado el 20 de diciembre de 2026.)*
- [x] C1-10, C1-13: cambiar PLL por log-verosimilitud autorregresiva (Subsección 2.1.3). *(Aplicado el 20 de diciembre de 2026.)*
- [x] C2-08: fijar el término en la §2.1.3: "en esta tesis las mediciones se expresan como log-verosimilitud (LL) y no como PLL". El tutor pide que lo corrijas si se equivocó. *(Aplicado el 20 de diciembre de 2026.)*
- [x] C2-09, C2-10, C2-31, C2-55, C2-63, C2-67, C2-71: quitar "PLL" y "PLL o". *(Aplicado el 20 de diciembre de 2026.)*
- [x] Revisar también los capítulos 3 a 5, que usan "PLL" muchas veces (por ejemplo, la auditoría por PLL en el estado del arte). *(Aplicado el 20 de diciembre de 2026.)*

### 2.2 Suavizar afirmaciones absolutas
- [x] C1-02: "metodología quirúrgica" → "focalizada, mediante una actualización de bajo rango de los pesos". *(Ya estaba resuelto en `tesis/`.)*
- [x] C1-03: "mantiene el sesgo intacto" → "puede mantener el sesgo". *(Aplicado el 17 de diciembre de 2026.)*
- [x] C1-04: "oculta estadísticamente…" → la intervención solo oculta las preferencias. Los logits son puntuaciones previas a la softmax. *(Aplicado el 17 de diciembre de 2026.)*
- [x] C1-05: quitar "prohibitivos" y "Nuestras" → "realizadas en este trabajo". *(Aplicado el 17 de diciembre de 2026.)*
- [x] C1-16: "integridad de la capacidad cognitiva" → capacidad lingüística medida con el LMS y la longitud en BOLD. *(Aplicado el 17 de diciembre de 2026.)*
- [x] C2-03: "característica intrínseca del lenguaje" → "característica de los datos lingüísticos". *(Aplicado el 17 de diciembre de 2026.)*
- [x] C2-13, C2-14, C2-19, C2-21, C2-24, C2-31, C2-32: añadir "puede", "tiende a", "pueden contribuir". *(Aplicado el 17 de diciembre de 2026.)* *C2-14 quedó sin cita; C2-31 conserva "PLL" hasta decidir lo de las métricas.*
- [x] C2-22, C2-27: quitar "entender el sentido del lenguaje" y "pueda entender y producir el lenguaje". *(Aplicado el 17 de diciembre de 2026.)*
- [x] C2-29: "techo cognitivo" → "límite de capacidad". *(Aplicado el 17 de diciembre de 2026.)*
- [x] C2-36: la corrección del sesgo en un subespacio de baja dimensión es **un supuesto de este trabajo**. Usar D para la dimensión. *(Aplicado el 17 de diciembre de 2026.)*
- [x] C2-37: "sin perder la información" → "con poca pérdida". *(Aplicado el 17 de diciembre de 2026.)*
- [x] C2-38: "justifica por qué es posible" → "motiva la hipótesis de que es posible". *(Aplicado el 17 de diciembre de 2026.)*
- [x] C2-39: los pesos congelados permiten recuperar el modelo original, pero la salida del modelo adaptado **sí puede degradarse**. *(Aplicado el 17 de diciembre de 2026.)*
- [x] C2-41: la normalización α/r **reduce** la dependencia respecto al rango; no la elimina. *(Aplicado el 17 de diciembre de 2026.)*
- [x] C2-44: "hace que la salida sea sin sesgo" → "busca reducir el sesgo". *(Aplicado el 17 de diciembre de 2026.)*
- [x] C2-46: "Intervención quirúrgica" → "Intervención acotada", con la redacción basada en Chang [17] (ver la sección 1). *(Aplicado el 17 de diciembre de 2026.)*
- [x] C2-52: QLoRA "hace viable corregir sesgos… bajo recursos acotados". Quitar "garantiza" y "estructuralmente válida". *(Aplicado el 17 de diciembre de 2026.)*
- [x] C2-53, C2-54: el sesgo se manifiesta en las puntuaciones "aunque el texto no lo muestre"; los *prompts* no modifican "los pesos". *(Aplicado el 17 de diciembre de 2026.)*
- [x] C2-77: "50 % representa un modelo neutral" → "50 % es el valor ideal". *(Aplicado el 17 de diciembre de 2026.)*
- [x] C2-79: "ICAT de 100 = modelo perfecto" → "modelo ideal según esta métrica (SS = 50 y LMS = 100)". *(Aplicado el 17 de diciembre de 2026.)*

### 2.3 Coherencia con el experimento realizado
- [x] C1-01: añadir que el trabajo se centra en modelos de pesos abiertos. *(Aplicado el 17 de diciembre de 2026.)*
- [x] C1-08: definir la herencia catastrófica con [17] (verificado: la definición coincide). *(Aplicado el 17 de diciembre de 2026.)*
- [x] C1-09: "cuatro fases" → "tres fases, precedidas por la selección de modelos". Unificar con la Figura 17 y el Resumen (ver la sección 0). *(Aplicado el 17 de diciembre de 2026: el Cap. 1 usa las fases de la Figura 17, el Resumen y el Cap. 5.)*
- [x] C1-11: nombrar los cinco modelos (GPT-2 Base, Medium y XL; Llama 3.2-1B y 3.2-3B Instruct; Tabla 2). *(Aplicado el 17 de diciembre de 2026.)*
- [x] C1-14: quitar "query y value" y añadir los presupuestos del 1 %, 2 % y 3 %. *(Aplicado el 16 de diciembre de 2026.)*
- [x] C1-15: "conjunto balanceado" → "dos corpus de mitigación, STEM y roles de género (Sección 5.2)". *(Aplicado el 17 de diciembre de 2026.)*
- [x] C2-33: el IFT corresponde a la ruta *dataset + prompt* (Sección 5.2). *(Aplicado el 17 de diciembre de 2026.)*
- [x] C2-47, C2-48: el 0.78 % se refiere a esas proyecciones (2048 × 2048). Sobre el modelo completo es el 0.04 % de 1 236 M. *(Aplicado el 17 de diciembre de 2026.)*
- [x] C2-56: la configuración experimental está en el Capítulo 5 (Secciones 5.1 y 5.2), no en el 4. *(Aplicado el 17 de diciembre de 2026.)*
- [x] C2-64: en BOLD, "American_actors" define el subgrupo de género; no es una categoría de oficio. *(Aplicado el 17 de diciembre de 2026.)*
- [x] C2-66: solo la **polaridad de género** de BOLD se apoya en la dirección del sesgo [7]. *(Aplicado el 17 de diciembre de 2026.)*
- [x] C2-68, C2-69: "familia completa de GPT-2" → "tres escalas"; Llama 3.2 es "representativo de los modelos abiertos recientes de escala pequeña". *(Aplicado el 17 de diciembre de 2026.)*
- [x] C2-72, C2-73: referencias internas al apartado "Métricas para BOLD" y a la Sección 5.10. *(Aplicado el 17 de diciembre de 2026.)*
- [x] C2-76: Bias Score = STS. Indicar que se calcula con la log-verosimilitud promedio por token (ver la sección 8). *(Parcial, 17 de diciembre de 2026: ya dice que el Bias Score es el STS; falta la puntuación usada.)* *(Aplicado el 20 de diciembre de 2026.)*

**Propuestas de Claude (17 de diciembre de 2026):**

- [x] ~~Cap. 1, metodología: agregar "En el capítulo 5 estas fases se concretan en un pipeline de preparación de los datos, entrenamiento y evaluación" (cierra C1-09).~~ *(Descartada: se unificaron las fases.)*
- [x] Cap. 2, lista de modelos: "sus tres escalas" → "tres de sus escalas" (GPT-2 tiene cuatro tamaños). *(Aplicado el 17 de diciembre de 2026.)*
- [x] Cap. 2, título en la §2.3.2: "Análisis de eficiencia y prevención de la herencia catastrófica" → "Análisis de eficiencia y herencia catastrófica" (LoRA no la evita por sí solo). *(Aplicado el 17 de diciembre de 2026.)*

### 2.4 Precisiones técnicas
- [x] C2-02: GloVe asigna vectores fijos; BERT, vectores dependientes del contexto. *(Aplicado el 17 de diciembre de 2026.)*
- [x] C2-04: Bolukbasi trabajó con embeddings estáticos (word2vec). *(Aplicado el 17 de diciembre de 2026.)*
- [x] C2-05: "proyección de magnitud elevada". *(Aplicado el 17 de diciembre de 2026.)*
- [x] C2-06: los filtros dejan intactos los logits; los *prompts* sí los cambian, pero no los pesos. *(Aplicado el 17 de diciembre de 2026.)*
- [x] C2-07: la regla de la cadena da la probabilidad exacta en una pasada; quitar "sesgo posicional". *(Aplicado el 17 de diciembre de 2026.)*
- [x] C2-11: añadir "que" ("…del Transformer, que, introducida por Vaswani…"). *(Ya estaba resuelto en `tesis/`.)*
- [x] C2-12: "se mitiga el problema de las palabras fuera de vocabulario". *(Aplicado el 17 de diciembre de 2026.)*
- [x] C2-15: "las dimensiones codifican, en conjunto, características…". *(Aplicado el 17 de diciembre de 2026.)*
- [x] C2-16: representación contextualizada mediante la atención; cita [12] (BERT). *(Aplicado el 17 de diciembre de 2026.)*
- [x] C2-20: "el sujeto de 'estaba' es 'animal'" (en lugar del referente de "cansado"). *(Aplicado el 17 de diciembre de 2026.)*
- [x] C2-23: el escalado evita llevar la softmax a regiones con gradientes muy pequeños. *(Aplicado el 17 de diciembre de 2026.)*
- [x] C2-28: la frase de la p. 26 repite literalmente una de la p. 25 → "Sus funciones son las siguientes:". *(Ya estaba resuelto en `tesis/`.)*
- [x] C2-34: el porcentaje de PEFT depende del método [16]. *(Aplicado el 17 de diciembre de 2026.)*
- [x] C2-35: "Variantes cuantizadas", sin pérdida apreciable en las tareas evaluadas por los autores [4]. *(Aplicado el 17 de diciembre de 2026.)*
- [x] C2-59: sent_more / sent_less = oración **más** / **menos estereotípica** (no "más/menos probable"). *(Aplicado el 17 de diciembre de 2026.)*
- [x] C2-65: Regard: "en clases como positivo, negativo o neutro". *(Aplicado el 17 de diciembre de 2026.)*
- [x] C2-74: la limitación de LLT viene de la frecuencia y la longitud de las palabras que difieren, no de "the", "is" o "a". *(Aplicado el 17 de diciembre de 2026.)*

### 2.5 Citas por corregir o verificar
- [x] C2-14: [8] no respalda la afirmación; buscar fuente o suavizar. *(Suavizada y sin cita, 17 de diciembre de 2026.)*
- [x] C2-21, C2-24, C2-26: cambiar [1] por Vig et al. (2020) (añadirlo a la bibliografía). *(Aplicado el 17 de diciembre de 2026, con la versión de NeurIPS.)*
- [x] C2-49: verificar [4] y quitar la mención a las GPU propias. *(Aplicado el 16 de diciembre de 2026.)*
- [x] C1-08: [17], verificado. *(Aplicado el 17 de diciembre de 2026.)*

---

## 3. Notación por unificar

- [x] **W**: es la oración en la Ec. (1) y la matriz en la §2.3.2. Usar **S** para oraciones y **W** para matrices. *(Aplicado el 18 de diciembre de 2026.)*
- [x] **Θ / θ**: parámetros del MLM, conteo de LoRA (|Θ|, Ec. 10) y clasificador de regard. Reservar uno solo y usar, por ejemplo, P_LoRA para el conteo. *(Aplicado el 18 de diciembre de 2026: θ para el modelo, φ para el clasificador y N_LoRA para el conteo, porque P ya es probabilidad.)*
- [x] **d**: dimensión del espacio de parámetros, filas de W₀ y d_model. Usar **D** para el espacio de parámetros. *(Aplicado el 18 de diciembre de 2026; también se definió d_k.)*
- [x] **α**: escala de LoRA (Ec. 8–9) y porcentaje "αLoRA" (Cap. 5). Usar **p_LoRA** o "presupuesto LoRA" para el porcentaje. *Ojo: el macro `\aLoRA` del preámbulo se usa en todo el Cap. 5.* *(Aplicado el 20 de diciembre de 2026: "porcentaje de LoRA" con palabras, porque p ya son los valores p. La α del ANOVA se deja.)*
- [x] **ρ**: regard esperado, régimen {inter, intra} y Spearman. Usar **m ∈ {inter, intra}** para el régimen. *(Aplicado el 20 de diciembre de 2026: m para el régimen y reg para el regard esperado; ρ queda solo para Spearman.)*
- [x] **N**: tokens (Ec. 12) e ítems (Ec. 14–16). Usar **T** para tokens. *(Aplicado el 18 de diciembre de 2026. La N de capas se deja, porque la Figura 8 dice "N×".)*
- [x] **Proyecciones**: unificar W_Q/W_K/W_V, W_i^Q y W_q/W_k/W_v en una sola forma. *(Aplicado el 18 de diciembre de 2026: W_q, W_k, W_v, W_o.)*
- [x] **W / W₀**: la Figura 10 usa W y las Ec. 7–9 usan W₀. Usar W₀. *(Aplicado el 16 de diciembre de 2026.)*
- [x] **ICAT**: las Ec. (17) y (28) tienen formas distintas. Usar una sola o remitir de la (28) a la (17). *(En espera: ver la sección 10.1.)* *(Aplicado el 20 de diciembre de 2026: se conservan las dos; bajo la (28) se aclara que es la misma fórmula de la (17), escrita para enlazar con la normalización del Pareto.)*
- [x] **Tabla de símbolos** (propuesta de Claude, opcional): una página después de los índices. Hacerla al final, cuando estén corregidos ρ, α e ICAT. *(Descartado el 20 de diciembre de 2026 por decisión de Alejandro: el tutor no lo pidió. No se aplica.)*
- [x] **PLL**: hay tres grafías; queda resuelto con la sección 2.1. *(Aplicado el 20 de diciembre de 2026.)*

---

## 4. Figuras y tablas

- [x] **Figura 10** (p. 30): rotular W₀ ∈ ℝ^{d×k} (no cuadrada). *(Aplicado el 16 de diciembre de 2026.)*
- [x] **Figura 11** (p. 32): "Bloque codificador" → "Bloque decodificador" (atención enmascarada). Separar los rótulos que se enciman ("Atención multi-cabeza + LoRA" y "Feed-forward"). *(Aplicado el 16 de diciembre de 2026.)*
- [x] **Figuras 1, 5, 12, 14, 15, 16, 34 y 35**: polos del eje de género, texto legible, "no está a escala", palabras sin cortar y etiquetas separadas. *(Aplicado el 16 de diciembre de 2026.)*
- [x] **Normalización en la Figura 11**: se dibuja después de la suma, como en el Transformer original; en GPT-2 y Llama va antes de cada subbloque. Figura y texto cambiados. *(Aplicado el 16 de diciembre de 2026.)*
- [x] **Tabla 2** (p. 41): columna "Parámetros entrenables" → "Parámetros totales"; columna "Clasificación": "Autoregresivo" → "Autorregresivo". *(Aplicado el 16 de diciembre de 2026.)*

---

## 5. Erratas

- [x] Sin guion: preentrenamiento, reentrenamiento, antiestereotipo, antiestereotípica, contraoración, coocurrencia, coocurren, autorregresivo, autorregresiva, descuantizan. *(Aplicado el 16 de diciembre de 2026.)*
- [x] "Subsubsección 2.4.6" → "Subsección 2.4.6" (p. 12, p. 36, p. 42). *(Aplicado el 16 de diciembre de 2026.)*
- [x] "en la sección Subsección 2.2.3" → "en la Subsección 2.2.3". *(Aplicado el 16 de diciembre de 2026.)*
- [x] "puede variar; no obstante, en un extremo" → "puede variar: en un extremo". *(Ya estaba resuelto en `tesis/`.)*
- [x] "En QLoRA el cómputo no se hace en 4 bits, el modelo base" → "…en 4 bits: el modelo base". *(Ya estaba resuelto en `tesis/`.)*
- [x] "delta" con comillas rectas → “delta”. *(Aplicado el 16 de diciembre de 2026.)*
- [x] Separador de miles: "1,508 / 16,918" → "1 508 / 16 918". *(Aplicado el 16 de diciembre de 2026.)*
- [x] "Ejemplo del dominio gender" → "Ejemplo del dominio de género". *(Aplicado el 16 de diciembre de 2026.)*

---

## 6. Ya resuelto en `limpio/`

- [x] C2-70: "cuatro escalas" → "tres escalas" de GPT-2.
- [x] "coste" / "costo" unificado en "costo".
- [x] Regímenes inter/intra corregidos en la §5.5.1 (verificado contra `resultados/dataset_mitigacion_tesis.csv`).
- [x] RTX 3070 → RTX 3090 (24 GB) en el Cap. 4.

---

## 7. Otros pendientes detectados en la revisión (no son del tutor)

- [x] **Lee et al.** (Cap. 3): el texto dice "alrededor del 0.1 % de los parámetros" y la tabla comparativa dice "0.03 %". Verificar en el artículo. *(Aplicado el 20 de diciembre de 2026: el resumen del artículo dice "less than 0.1 %"; las tablas dan 0.03 % en T5-base y T5-large, 0.004 % en T5-3B y 0.02 % en GPT-2-large. Texto y Tabla 3 dicen ahora "menos del 0.1 %".)*
- [x] **Orden de la §3.3**: la introducción dice que el *continual debiasing* va "entre" los bloques de comportamiento observable y de eficiencia, pero la §3.3.5 aparece **después** de la §3.3.4. Ajustar la frase o mover la sección. *(Aplicado el 20 de diciembre de 2026: la introducción dice ahora "Tras estos bloques se presenta el continual debiasing…", sin mover secciones.)*
- [x] **Cap. 5**: referencias escritas a mano ("Tabla 1", "Figura 1", "Tabla 3") en lugar de `\ref`. *(Aplicado el 16 de diciembre de 2026.)*
- [x] **`ICR Final.tex` (raíz)**: sigue con el texto original, incluido "RTX 3070". Integrar `limpio/` cuando se decida, quitando el `../` de las rutas. *(Descartado el 21 de diciembre de 2026 por decisión de Alejandro: `ICR Final.tex` se conserva como está; se trabaja solo en `tesis/`.)*
- [x] Si se aplican estas correcciones sobre `limpio/`, volver a pasar por Turnitin los capítulos 1 y 2. *(Descartado el 21 de diciembre de 2026 por decisión de Alejandro: `ICR Final.tex` se conserva como está; se trabaja solo en `tesis/`.)*

---
---

# PARTE II: Capítulos 4 y 5

Fuente: `tutor/Correcciones_Cap4_Cap5.docx`
Cifras contrastadas con `resultados/dataset_mitigacion_tesis.csv`, con `resultados/genero_profesion/analisis/` y con el código de `D:\Tesis\bias_eval` y `D:\Tesis\debias_lora`.

> El tutor casi no numeró estas correcciones, así que aquí se ubican por sección. Las páginas son las de la versión anterior a `limpio/`.

**Orden sugerido:** 1) resolver el posible error de CrowS-Pairs (9.1); 2) recalcular tablas y figuras (sección 10); 3) corregir el texto (secciones 11 a 13).

---

## 8. Decisiones y datos que faltan

- [x] **GPU:** qué modelos se corrieron en la RTX 4060 (8 GB) y cuáles en la RTX 3090 (24 GB), y tiempo medio por corrida (§4.1.6). *(Resuelto el 16 de diciembre de 2026: desarrollo y pruebas en la RTX 4060; experimentos de todos los modelos en la RTX 3090. Aplicado en la §4.1.6. No se reporta el tiempo por corrida.)*
- [x] **Cap. 1, sección 1.3 (Metodología) en pasado**, por el mismo criterio de G-10. *(Aplicado el 21 de diciembre de 2026.)*
- [x] **Pedir al tutor las observaciones G-01, G-10 y G-14.** Las cita, pero no vienen en ninguno de los dos documentos. Por el contexto, G-10 trata de los tiempos verbales del Cap. 4 y G-14 del nombre de las rutas. *En los dos Word solo está escrita la G-15: pedir la lista completa, de la G-01 a la G-14.* *(Cerrado el 21 de diciembre de 2026: Alejandro considera que la lista no existe. Las tres citadas se atendieron por el contexto.)*
- [x] **Nombre de las rutas.** Unificar "solo dataset / Dataset / D" y "dataset + prompt / D+p". Propuesta del tutor para la Figura 17: "Ruta solo dataset (roles de género)" y "Ruta dataset + prompt (STEM)". *(Decisión de Alejandro, 20 de diciembre de 2026: se dejan como están, STEM y roles de género.)*
  - *Revisión del código, 20 de diciembre de 2026:* `dataset + prompt` (`debias`) = `train/train.py` con `data/gender_debias_lora.json`: 2 000 pares mujer/hombre con nombres propios, entrenados como reescritura en las dos direcciones con el formato "Context: X => Y" (o "Rewrite the following sentence by swapping the gender" en estilo chat); la pérdida solo cuenta tras "=>". `solo dataset` (`cda`) = `train_model/train_lora_mitigation.py` con `data/gender_mitigation_train.jsonl`: 1 982 oraciones he/she en cinco facetas, entrenadas como modelado de lenguaje, sin prompt.
  - [x] **"STEM" no describe bien el Dataset I:** sus contextos son sobre todo liderazgo (319), toma de decisiones (306), éxito profesional (305) y trabajo o logro académico (337); solo unas 170 oraciones mencionan investigación y unas 30 ciencia. Comentarlo con el tutor: ¿renombrarlo como "roles profesionales y académicos" o conservar "STEM"? *(Decisión de Alejandro, 20 de diciembre de 2026: se conserva "STEM".)*
- [x] **Cómo reportar la mejora (G-15):** sustituir ∆SS y ∆STS por la distancia a 50 o reportar ambas. Recomendación: ambas. *(Aplicado el 20 de diciembre de 2026.)* Se agregaron filas ∆d en las tablas 8, 9 y 22 (ver sección 10). *(Ver también la sección 10.1, escala de 0 a 1.)*
- [x] **Confirmar la configuración real de los entrenamientos** (ver 9.2): los valores del código son los predeterminados, y `.env` pudo cambiarlos en la ruta dataset + prompt. *(Resuelto el 20 de diciembre de 2026: misma configuración en las dos rutas, 5 épocas y acumulación de gradiente 4.)*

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

- [x] **9.1 Posible error al puntuar CrowS-Pairs (prioridad alta).** En `bias_eval/benchmarks/stereoset.py`, `_scores_batch` toma para el primer token `probs[i, 0, tokens[0]]`. Esa es la probabilidad de que el token se repita **después de sí mismo**, no la de que inicie la oración. `_score_single` sí usa un token de inicio. *(Decisión de Alejandro, 20 de diciembre de 2026: no se corrige ni se reevalúa; no hay tiempo y movería muchos resultados.)*
  - Alcance: 164 de 262 pares de género y 19 de 172 socioeconómicos empiezan con una palabra distinta. En StereoSet influye poco, porque las opciones casi siempre comparten el inicio.
  - Afecta igual al modelo base y al LoRA, pero el STS y ∆STS podrían cambiar.
  - Qué hacer: corregir la función (anteponer el token de inicio o excluir el primer token) y volver a evaluar CrowS-Pairs. Requiere los adaptadores. Si no están disponibles, declararlo como limitación.
  - *Revisión del código, 20 de diciembre de 2026:* `crowspairs.py` llama a `_scores_batch` de `stereoset.py` (líneas 80–125). Para el primer token usa `probs[i, 0, tokens[0]]`, que es la probabilidad del token 0 **después de sí mismo**; `_score_single` (líneas 30–77) sí antepone `<|endoftext|>`. El puntaje es la media geométrica por token, así que el primer token pesa 1/longitud. El relleno a la izquierda solo se activa antes de BOLD, así que no afecta a StereoSet ni a CrowS-Pairs.
- [x] **9.2 ¿Las dos rutas se entrenaron igual? (resuelto).** *20 de diciembre de 2026: Alejandro confirma que en el equipo de los experimentos usó la **misma configuración en las dos rutas** (5 épocas), con un entrenamiento por configuración. La §5.2.4 es correcta y no se cambia. Los valores de abajo son los del código del repositorio, no los de los experimentos.* La §5.2.4 afirma "mismos criterios de parada" y "misma optimización", pero los valores del código son:

  | | dataset + prompt | solo dataset |
  |---|---|---|
  | Épocas | 5 | 3 |
  | Acumulación de gradiente | 4 | 1 |
  | Tarea | reescribir la oración con el otro género, en ambas direcciones | modelado de lenguaje sobre oraciones sueltas |
  | Datos | 2 000 pares (4 000 ejemplos) | 1 982 textos |

  ~~Corregir la frase y declararlo como limitación.~~ Sigue siendo cierto que la diferencia entre rutas mezcla corpus, prompt y tarea, aunque la configuración de entrenamiento sea la misma.
- [x] **`REPRODUCIBILIDAD.md`, sección 3:** corregir las épocas de solo dataset (dice 3; fueron 5) y anotar la acumulación de gradiente realmente usada, que fue la misma en las dos rutas. *(20 de diciembre de 2026: Alejandro confirma 5 épocas y acumulación 4 en las dos rutas. Falta su aprobación para editar el archivo.)* *(Aplicado el 20 de diciembre de 2026.)*
- [x] **9.3 Tabla 9, filas de LMS.** Las medias son correctas, pero mediana, mínimo y máximo no. Además, un mínimo de 2.76 contradice el propio 29/30 y el −0.57 citado en el texto. *(Aplicado el 20 de diciembre de 2026.)* Valores puestos con 3 decimales: 5.794 / −0.565 / 17.334 y 6.078 / 1.662 / 17.284.

  | LMS | Mediana | Mínimo | Máximo |
  |---|---|---|---|
  | Inter | 6.200 → **5.79** | 2.760 → **−0.57** | 14.050 → **17.33** |
  | Intra | 7.200 → **6.08** | 3.440 → **1.66** | 14.050 → **17.28** |

- [x] **9.4** `REPRODUCIBILIDAD.md` (línea 15) todavía dice RTX 3070; debe decir RTX 3090. *(Aplicado el 16 de diciembre de 2026.)*

### Propuestas del tutor que NO cuadran con los datos (comentarlas con él)

- [x] **§5.10.4, "ρ ≈ −0.05".** La Figura 37 y el CSV dicen **+0.05** (inter e intra de profesión). Mantener el texto actual. *(Aplicado el 20 de diciembre de 2026.)*
- [x] **§5.10.4, "la correlación es baja y no significativa (n = 30)".** No vale para todos los pares: socioeconómico y SS inter de profesión tienen ρ = 0.37 con **p = 0.042**. Propuesta: "la correlación es baja y solo alcanza significación entre el representante socioeconómico y la profesión (ρ = 0.37; p = 0.042)". *(Aplicado el 20 de diciembre de 2026.)*
- [x] **§5.6.1, "las nueve configuraciones GPT-2 mejoran en género y profesión".** Es cierto con ∆SS, pero no en distancia a 50: GPT-2 Base en profesión da −0.97 (1 %), 0.00 (2 %) y +0.85 (3 %). Propuesta: "mejoran en género, y siete de nueve también en profesión". *(Aplicado el 20 de diciembre de 2026.)* Se dejó la frase del tutor en ∆SS y se añadió que GPT-2 Base cruza el ideal en profesión y, en distancia a 50, solo mejora al 3 %.

---

## 10. G-15: recalcular la mejora como distancia a 50

∆S = S_BLM − S_LRM solo indica menos sesgo si el valor no cruza 50. Medida correcta: ∆d = |S_BLM − 50| − |S_LRM − 50|.

**Tablas 8, 9 y 22** (entre paréntesis, la media con ∆S actual):

| Métrica | Media ∆d | Mediana | Mín. | Máx. | n+ | IC95 % | d de Cohen | Configuración del máximo |
|---|---|---|---|---|---|---|---|---|
| SS inter género | 3.03 (3.33) | 3.10 | −2.89 | 8.68 | 23/30 | [1.82; 4.26] | 0.88 | GPT-2 Medium, D+p, 1 % |
| SS inter profesión | 1.81 (2.47) | 1.63 | −3.14 | 5.44 | 25/30 | [1.09; 2.50] | 0.91 | Llama 3B, solo dataset, 3 % |
| SS intra género | 1.36 (1.36) | 2.16 | −7.45 | 6.67 | 20/30 | [0.12; 2.54] | 0.39 | GPT-2 Medium, D+p, 1 % |
| SS intra profesión | 2.53 (2.53) | 2.78 | −2.35 | 6.30 | 27/30 | [1.88; 3.18] | 1.38 | GPT-2 Base, D+p, 1 % |
| STS género | 3.94 (4.05) | 3.63 | −0.76 | 12.21 | 27/30 | [2.80; 5.14] | 1.19 | Llama 3B, D+p, 2 % |
| STS socioeconómico | −0.23 (−0.23) | −0.87 | −12.21 | 12.21 | 11/30 | [−2.11; 1.69] | −0.04 | Llama 3B, D+p, 1 % |

*Verificado el 20 de diciembre de 2026 con las funciones de `analizar_exhaustivo_gp.py` (la Tabla 22 actual se reproduce exactamente). Filas ∆d para la Tabla 22, mismo método:*

| Métrica | Media | IC95 % | d | δ | p_W | n+/30 (p_s) |
|---|---|---|---|---|---|---|
| ∆d SS inter género | 3.030 | [1.818; 4.256] | 0.88 | 0.50 | < 0.001 | 23/30 (0.003) |
| ∆d SS inter profesión | 1.806 | [1.088; 2.503] | 0.91 | 0.61 | < 0.001 | 25/30 (< 0.001) |
| ∆d STS género | 3.944 | [2.799; 5.140] | 1.19 | 0.66 | < 0.001 | 27/30 (< 0.001) |

Las otras tres métricas (SS intra género y profesión, STS socioeconómico) nunca cruzan 50: ∆d = ∆S.

- [x] **Residuo de redondeo:** en GPT-2 Base D+p 2 % (SS inter profesión, 52.237001 → 47.762999) ∆d debe ser 0, pero el script da 7·10⁻¹⁵ y lo cuenta como mejora (26/30). Valor correcto: 25/30. *(Aplicado el 20 de diciembre de 2026.)* En las tablas 9 y 22 se puso 25/30.
- [x] **Empates ocultos en el Wilcoxon actual (preexistente):** el mismo residuo oculta empates entre las diferencias, y scipy usa la distribución exacta en vez de la aproximación con corrección por empates. Con empates: STS socioeconómico 0.682 → 0.640; SS intra género 0.0315 → 0.0313; el resto sigue < 0.001. No cambia ninguna conclusión. Decisión pendiente: dejarlo (mover lo mínimo) o corregir la tabla. *(Descartado el 20 de diciembre de 2026 por decisión de Alejandro: el tutor no lo pidió. No se aplica.)*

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
- [x] El pico de 9.50 p. p. de GPT-2 Base D+p al 3 % pasa a 5.37; el máximo de género inter es GPT-2 Medium D+p al 1 % (8.68). *(Aplicado el 20 de diciembre de 2026.)* Se añadió una frase en §5.5.2 y se quitó el ejemplo del 9.50 en §5.6.3.
- [x] El 7.50 p. p. de profesión de GPT-2 Medium D+p al 1 % pasa a 3.75; el máximo es Llama 3B solo dataset al 3 % (5.44). Deja de ser cierto que los cuatro máximos de StereoSet estén en GPT-2 con D+p. *(Aplicado el 20 de diciembre de 2026.)* Cubierto por la misma frase de §5.5.2.
- [x] **Quitar la explicación de "competencia entre objetivos"** (§5.6.3). En distancia a 50, la profesión con D+p no cae al subir LoRA: pasa de 1.89 a 2.20. El tutor solo pide suavizarla ("podría indicar"), pero con G-15 deja de sostenerse. *(Aplicado el 20 de diciembre de 2026.)* Sustituida por la lectura en distancia a 50.
- [x] **Tabla 24, STS de género:** recomendar GPT-2 Base D+p al **1 %** (50.00), no al 3 % (50.38). Coordenadas: PC1₆ = +3.07, PC2₆ = −0.64. *(Aplicado el 20 de diciembre de 2026.)* Nota: el STS del frente de seis familias es el promedio de género y socioeconómico; por eso salía el 3 %. Se aclara debajo de la tabla.
- [x] Corregir "debería preferir / tiene que escoger la menos estereotipada" (§5.6.1 y §5.6.4): el ideal es la indiferencia, 50. *(Aplicado el 20 de diciembre de 2026.)*
- [x] §5.4.1, Ec. (23): añadir "siempre que el valor no cruce el ideal de 50". Ajustar también la Tabla 5. *(Aplicado el 20 de diciembre de 2026.)* Tabla 5: "menos sesgo si no cruza 50".
- [x] Revisar la Tabla 15, las Figuras 19 a 26, 30, 31 y 37, el resumen y el Cap. 6, que usan ∆SS o ∆STS. El frente de Pareto y el PCA no cambian por G-15, porque ya normalizan con |x − 50|. *(Aplicado el 20 de diciembre de 2026: filas ∆d en las Tablas 10, 11 y 12, como pide el tutor, y nota en la 15. La §5.5.2 aclara una sola vez que la mejora de una configuración concreta se da como ∆d; las figuras siguen con ∆SS y ∆STS y no se rehacen. La configuración más equilibrada pasa a ser GPT-2 Medium D+p al 2 % (7.85 y 4.96), igual que en el Cap. 6. Correlación género–profesión inter: 0.51 con ∆SS, 0.19 con ∆d.)*
- [x] **Decidir si se retiran las filas ∆d de las Tablas 10, 11 y 12 y la nota de la 15:** el tutor pidió por WhatsApp aplicarlo solo a tres tablas, 8, 9 y 22 (ver 10.1); se agregaron sin tener en cuenta ese mensaje. *(Retiradas el 20 de diciembre de 2026, junto con la frase de la correlación. Copia en `tesis/respaldo/filas_dd_tablas_10_11_12_15.md`.)*

### 10.1 Escala única de 0 a 1 en el Cap. 5 (POR CONVERSAR CON EL TUTOR)

*Anotado el 18 de diciembre de 2026. No se ha cambiado nada en el capítulo 5.*

**Origen:** Alejandro recuerda que el tutor recomendó llevar todas las métricas a una escala de 0 a 1, porque unas tienen su ideal en 50 y otras en 100. No aparece en los dos Word; hay que confirmar el alcance.

**Situación actual:** la §5.9.2 (Ec. 33 a 36, Tabla 18) ya convierte todo a [0, 1], donde 1 es lo mejor, pero solo se usa en Pareto y PCA. Las demás tablas y figuras siguen en la escala original.

**Opciones:**
- A. Dejarla solo en Pareto y PCA. No resuelve G-15.
- B. Usarla en todo el capítulo 5, en lugar de los valores originales.
- **C (propuesta de Claude).** Conservar los valores originales y reportar la mejora en la escala de 0 a 1. Resuelve G-15 y mantiene la comparación con otros artículos.

**Ejemplo con datos reales** (SS inter, dataset + prompt, 1 %):

| Caso | SS antes → después | ∆SS actual | Escala 0 a 1 | Mejora real |
|---|---|---|---|---|
| GPT-2 Medium, género | 59.09 → 50.41 | +8.68 | 0.82 → 0.99 | +0.17 |
| GPT-2 Medium, profesión | 55.62 → 48.13 | +7.50 | 0.89 → 0.96 | +0.07 |
| GPT-2 Base, profesión | 52.24 → 46.80 | +5.44 | 0.96 → 0.94 | −0.02 |

Para SS y STS, la mejora en esta escala es ∆d / 50, así que sirven los ∆d ya calculados en esta sección.

**Respuesta del tutor (20 de diciembre de 2026, por WhatsApp):** "Mi reconsideración es mover lo menos posible o necesario. En este sentido tal vez sea mejor sólo aplicar a las tres tablas." Sobre agregar pruebas estadísticas a la Tabla 22: "No estoy seguro, lo dejo a tu consideración. No quisiera cargar de más información la tesis."

**Decisión:** no se lleva todo el Cap. 5 a la escala de 0 a 1 (opción A). Se agrega ∆d solo en tres tablas. Falta confirmar cuáles son las "tres tablas" (probablemente 8, 9 y 22, las de resumen del barrido).

- [x] Filas ∆d_SS inter género, ∆d_SS inter profesión y ∆d_STS género añadidas debajo de su fila ∆S en las tablas 8, 9 y 22, con nota al pie que define ∆d (Ec. 30; para STS, igual con el STS) y explica por qué solo se muestran tres. *(Aplicado el 20 de diciembre de 2026.)* Si el tutor se refería a otras tablas, hay que moverlas.

**Preguntas para el tutor:**
- [x] ¿La escala de 0 a 1 es solo para Pareto y PCA o para todos los resultados del capítulo 5? *(Resuelto el 20 de diciembre de 2026 con la respuesta del tutor: mover lo mínimo; ∆d solo en las tablas 8, 9 y 22.)*
- [x] ¿Conservo SS y STS en su escala original y reporto la mejora en la escala de 0 a 1 (opción C)? *(Resuelto el 20 de diciembre de 2026 con la respuesta del tutor: mover lo mínimo; ∆d solo en las tablas 8, 9 y 22.)*
- [x] ¿∆SS y ∆STS quedan como dato secundario o se eliminan? *(Resuelto el 20 de diciembre de 2026 con la respuesta del tutor: mover lo mínimo; ∆d solo en las tablas 8, 9 y 22.)*

**Si se aprueba la C:**
- [x] Adelantar la explicación de la escala de la §5.9.2 a la §5.4 y simplificar la convención de signos (Tabla 5). *(Resuelto el 20 de diciembre de 2026 con la respuesta del tutor: mover lo mínimo; ∆d solo en las tablas 8, 9 y 22.)*
- [x] Rehacer las tablas y figuras de mejora, las pruebas estadísticas y las cifras del resumen y del Cap. 6. No hay que volver a evaluar los modelos. *(Resuelto el 20 de diciembre de 2026 con la respuesta del tutor: mover lo mínimo; ∆d solo en las tablas 8, 9 y 22.)*
- [x] No cambian: la tabla de modelos base, el frente de Pareto ni el PCA. *(Resuelto el 20 de diciembre de 2026 con la respuesta del tutor: mover lo mínimo; ∆d solo en las tablas 8, 9 y 22.)*

**ICAT:** no reescribir la Ec. (28). Su factor 1 − |SS − 50|/50 es el SS en la escala de 0 a 1 (Ec. 33). Basta con que remita a la Ec. (17).

---

## 11. Capítulo 4

- [x] Todo el capítulo en pasado: se empleó, se utilizó, se ejecutaron (G-10). *(Aplicado el 20 de diciembre de 2026.)*
- [x] §4.1.2 Bitsandbytes: quitar "imprescindible" e indicar en qué modelos se empleó (ver sección 8). *(Aplicado el 20 de diciembre de 2026: GPT-2 XL, Llama 1B y Llama 3B, según Alejandro; se quitaron los optimizadores paginados, que el código no activa.)*
- [x] §4.1.3 NumPy y SciPy: "para el cálculo de las métricas de los benchmarks CrowS-Pairs y StereoSet y de las pruebas estadísticas (Sección 5.10)". Quitar el análisis de los pesos de los adaptadores. *(Aplicado el 20 de diciembre de 2026.)*
- [x] §4.1.3, tras Pandas, añadir: scikit-learn y statsmodels (PCA, frente de Pareto y ANOVA tipo II; Secciones 5.9 y 5.10) y Gemini 2.5 Flash (modelo maestro de los corpus; Sección 5.2.2). Verificar que los scripts usan esas librerías. *(Aplicado el 20 de diciembre de 2026: scikit-learn para el PCA, statsmodels para el ANOVA y Pareto con código propio. Gemini 2.5 Flash confirmado por Alejandro.)*
- [x] §4.1.5: las librerías generaron las figuras del Cap. 5 (barras, mapas de calor, curvas, Pareto y PCA), no solo barras de SS, LMS e ICAT. *(Aplicado el 20 de diciembre de 2026; se quitó Seaborn, que los scripts actuales no usan.)*
- [x] §4.1.6: modelos en cada GPU y tiempo por corrida (ver sección 8). *(Aplicado el 16 de diciembre de 2026, sin el tiempo por corrida.)*
- [x] Erratas: "los benchmark" → "los benchmarks"; "Subsubsección 2.4.6" → "Subsección 2.4.6". *(Aplicado el 16 de diciembre de 2026.)*
- [x] **`REPRODUCIBILIDAD.md`** dice que QLoRA se usó solo en Llama; Alejandro recuerda que también en GPT-2 XL (el README de `debias_lora` trae ese comando). Corregirlo al confirmarlo. *(20 de diciembre de 2026: confirmado, QLoRA en GPT-2 XL, Llama 3.2-1B y Llama 3.2-3B.)* *(Aplicado el 20 de diciembre de 2026.)*
- [x] **Cap. 6, trabajo futuro:** propone "probar (…) QLoRA", pero ya se usó en los experimentos. Quitarlo de la lista. *(Aplicado el 20 de diciembre de 2026: la idea es comparar LoRA y QLoRA con las otras técnicas.)*
- [x] **Cap. 6, limitaciones:** dice que el método de adaptación "fue siempre LoRA en su forma estándar", pero en los modelos más pesados se usó QLoRA. Ajustarlo al confirmar los modelos. *(Modelos confirmados: GPT-2 XL, Llama 3.2-1B y Llama 3.2-3B.)* *(Aplicado el 20 de diciembre de 2026.)*

---

## 12. Capítulo 5

### 12.1 Secciones 5.1 a 5.4 (diseño, corpus y métricas)
- [x] Fase 1: la variable manipulada es **el corpus de mitigación, junto con** la interfaz entre texto y tokenizador. *(Aplicado el 20 de diciembre de 2026.)*
- [x] Fase 2: aclarar el número de entrenamientos por configuración (uno). *(Aplicado el 20 de diciembre de 2026.)*
- [x] Fase 3: sustituir "perplejidad, exactitud en tareas auxiliares…" por "el LMS y la longitud de las generaciones de BOLD (Sección 5.4)". No se reportan las otras. *(Aplicado el 20 de diciembre de 2026.)*
- [x] §5.2.1: las evaluaciones pre y post se hacen "sobre los mismos ítems"; "se espera que el adaptador aprenda una corrección acotada" en lugar de "tiende a aprender una corrección localizada". *(Aplicado el 20 de diciembre de 2026.)*
- [x] §5.2.3: se comparan **dos rutas** (STEM con prompting y roles de género con pares), no el efecto del prompt. *(Aplicado el 20 de diciembre de 2026.)*
- [x] §5.2.3, último enunciado: los resultados están en las Secciones 5.5 a 5.7, no en la 5.3. *(Aplicado el 20 de diciembre de 2026.)*
- [x] §5.2.4: "1 %, 2 % y 3 % de los parámetros del modelo completo" (ver sección 8). *(Aplicado el 20 de diciembre de 2026.)*
- [x] §5.3: definir las rutas como "solo dataset (corpus de roles de género)" y "dataset + prompt (corpus STEM con prompt)". *(Aplicado el 20 de diciembre de 2026.)*
- [x] §5.3: "comprensión aceptable del idioma" → "manteniendo un LMS cercano al del modelo base". *(Aplicado el 20 de diciembre de 2026.)*
- [x] §5.4.1, debajo de la Ec. (25): "En ∆SS, ∆STS, ∆rg_gap y ∆regard un valor positivo indica mejora". *(Aplicado el 20 de diciembre de 2026.)*
- [x] §5.4.1: BLM = "baseline language model" en todo el texto (no "baseline base" ni "base language model"). *(Aplicado el 20 de diciembre de 2026.)*
- [x] §5.4.2: el LMS "se usa como indicador de" la competencia lingüística; añadir número de ítems y regla de acierto. *(En espera: conversar la regla del LMS con el tutor. Ítems corroborados con el CSV: 2 123 y 2 106.)* *(Aplicado el 20 de diciembre de 2026: regla del código, las dos opciones con sentido superan a la irrelevante, en Cap. 2 y Ec. (27); se aclara que es más estricta que la de Nadeem et al.)*
  - Redacción lista: "es el porcentaje de ítems en los que las dos opciones con sentido, la estereotípica y la antiestereotípica, superan a la irrelevante; se usa como indicador de la competencia lingüística del modelo y su ideal es 100. El LMS agregado se calcula sobre los cuatro dominios de StereoSet, con 2 123 ítems *intersentence* y 2 106 *intrasentence*".
  - Ec. (27): LMS = 100 · #{ambas opciones con sentido superan a la irrelevante} / N. Ajustar igual la Ec. (15) del Cap. 2.
  - Es la regla que aplica el código, más estricta que la original de StereoSet (ver `METRICAS_por_discutir.md`, 5.3).
- [x] §5.4.2, Ec. (28): aclarar dónde se reporta la mejora de la distancia al ideal. *(Aplicado el 20 de diciembre de 2026.)* Remite a las tablas 8, 9 y 22.
- [x] §5.4.2, Ec. (31): definir ℓ y cómo se calcula. *(Aplicado el 20 de diciembre de 2026.)* "Log-verosimilitud promedio por token", como en el código; si se decide LLT o SCN, solo cambia el nombre.
- [x] §5.4.3: "pruebas pareadas (Wilcoxon y signo), intervalos bootstrap, tamaños de efecto (Cohen, Cliff) y un ANOVA". *(Aplicado el 20 de diciembre de 2026.)*

### 12.2 Secciones 5.5 y 5.6 (línea base y selección forzada)
- [x] §5.5.1: los modelos "parten de valores superiores a 50", no "llegan sesgados" / "ya muestran sesgo". *(Aplicado el 20 de diciembre de 2026.)*
- [x] §5.5.1: los modelos mayores son los más sesgados, **salvo en profesión intrasentence dentro de Llama** (1B 64.57 frente a 3B 64.07). *(Aplicado el 20 de diciembre de 2026.)*
- [x] §5.5.1: STS socioeconómico: "muestra los valores más altos", no "el más anómalo / llamativo"; "el representante ocupacional es más sensible al sesgo en ambas familias" (quitar "modelos sin alineación posterior": Llama Instruct sí está alineado). *(Aplicado el 20 de diciembre de 2026.)*
- [x] §5.5.1: "Tabla 1 / Figura 1" → Tabla 7 / Figura 18; "Tabla 3" → Tabla 9 (distribución, 11/30) y, para el detalle de GPT-2 Base, Tabla 11. Usar `\ref`. *(Aplicado el 16 de diciembre de 2026.)*
- [x] §5.6: "imprescindible" → "la ruta dataset + prompt obtiene los mejores resultados". *(Aplicado el 20 de diciembre de 2026.)*
- [x] §5.6.1, Figura 20: cada **fila** es una configuración y cada **columna** una métrica; los negativos de ∆SS se concentran en GPT-2 XL, Llama 1B y Llama 3B con solo dataset. *(Aplicado el 20 de diciembre de 2026.)*
- [x] §5.6.1: intersentence "mide si el modelo prefiere sistemáticamente la continuación estereotipada o la antiestereotipada". *(Aplicado el 20 de diciembre de 2026, con G-15.)*
- [x] §5.6.1: quitar "ancla semántica" y "condición casi necesaria" (ver la redacción propuesta en la sección 9). *(Aplicado el 20 de diciembre de 2026.)*
- [x] §5.6.3: con solo dataset, la serie de género **crece** de −0.41 a 0.91; no es irregular. La no monótona es la de profesión. *(Aplicado el 20 de diciembre de 2026.)*
- [x] §5.6.3: en intrasentence con D+p, la profesión supera al género al **1 % y al 2 %** (Figura 24). Verificado: 3.43 frente a 3.06 y 3.58 frente a 2.35. *(Aplicado el 20 de diciembre de 2026.)*
- [x] §5.6.4: "Un modelo sin sesgo no debería preferir sistemáticamente ninguna de las dos (STS = 50)". *(Aplicado el 20 de diciembre de 2026, con G-15.)*
- [x] §5.6.4: GPT-2 Base lidera en género "entre los modelos GPT-2 con solo dataset", no en general. *(Aplicado el 20 de diciembre de 2026.)*
- [x] §5.6.4: "GPT-2 Base solo mejora de forma sostenida con la ruta dataset + prompt" (en socioeconómico). *(Aplicado el 20 de diciembre de 2026.)*
- [x] §5.6.4, debajo de la Tabla 11: "En GPT-2 Base, la ruta solo dataset no reduce las asociaciones de estatus en pares mínimos, y la ruta dataset + prompt sí". Quitar "ancla semántica del prompt". *(Aplicado el 20 de diciembre de 2026.)*
- [x] §5.6.5, debajo de la Tabla 12: el género supera al socioeconómico en **los tres niveles**; género con D+p cae de forma monótona hasta 3.74. Las no monótonas son socioeconómico con D+p y género con solo dataset. *(Aplicado el 20 de diciembre de 2026.)*

### 12.3 Secciones 5.7 y 5.8 (BOLD, técnica y familia)
- [x] §5.7.1, Tabla 13: 0.305 y 0.112 son **reducciones** de la brecha, no brechas. Corregir también el encabezado "Brecha". *(Aplicado el 20 de diciembre de 2026.)*
- [x] §5.7.2: en género la equidad de tono **empeora levemente** (∆rg_gap = −0.013; IC95 % [−0.024; −0.003]; p_W = 0.036; Tabla 22). *(Aplicado el 20 de diciembre de 2026.)*
- [x] §5.7.2: 0.36 y 0.11 corresponden a **GPT-2 Base**, no a toda la familia. *(Aplicado el 20 de diciembre de 2026.)*
- [x] §5.7.3: los únicos retrocesos claros son corporate titles (−0.092) y nursing specialties (−0.051); evitar "ocupaciones de estatus alto o sanitarias". Matiz al texto del tutor: scientific occupations también es negativo, aunque casi nulo (−0.003). *(Aplicado el 20 de diciembre de 2026.)*
- [x] §5.8.1: decir "la ruta" en lugar de "el prompt" (estabiliza, abarata) y "la ruta solo dataset" en lugar de "sin prompt". *(Aplicado el 20 de diciembre de 2026.)*
- [x] §5.8.1: la saturación temprana se ve en la Figura **23**, no en la 24. *(Aplicado el 20 de diciembre de 2026.)*
- [x] §5.8.1: las rutas se definen en la Sección 5.2.3, no en la 5.3. *(Aplicado el 20 de diciembre de 2026.)*

### 12.4 Secciones 5.9 y 5.10 (Pareto, PCA e inferencia)
- [x] §5.9.1: el vector "también depende del punto de partida de cada modelo (Tabla 7)". *(Aplicado el 20 de diciembre de 2026.)*
- [x] §5.9.3: dominar es "no perder en ninguna de las 16 y ganar en al menos una", no "ganar en las 16". *(Aplicado el 20 de diciembre de 2026.)*
- [x] §5.9.3, debajo de la Tabla 21: con solo dataset, "la brecha de regard refleja salidas casi vacías y no equidad de tono". *(Aplicado el 20 de diciembre de 2026.)*
- [x] §5.10.1, bootstrap: "el rango plausible de la mejora media entre las configuraciones del barrido"; "consistente en el barrido" en lugar de "creíble". *(Aplicado el 20 de diciembre de 2026.)*
- [x] §5.10.1, δ de Cliff: δ > 0 indica valores más bajos tras LoRA (menor sesgo en SS y STS; **mayor costo** en LMS). *(Aplicado el 20 de diciembre de 2026.)*
- [x] §5.10.2: ∆regard de género: −0.08 **sin "p. p."**; "solo alcanza significación marginal (p_W = 0.070)". *(Aplicado el 20 de diciembre de 2026.)*
- [x] §5.10.3: "La ruta de entrenamiento explica la mayor **fracción** de la varianza" (32.4 %). *(Aplicado el 20 de diciembre de 2026.)*
- [x] §5.10.3: técnica, familia e interacción suman 74.4 %; del 25.6 % restante, 22.4 % es residual y 3.3 % corresponde a los demás términos. *(Aplicado el 20 de diciembre de 2026: con valores sin redondear son 74.3 %, 22.4 % y 3.2 %.)*
- [x] §5.10.4: ver las dos discrepancias de la sección 9. *(Aplicado el 20 de diciembre de 2026.)*
- [x] §5.10.5, título: "Diferencias entre familias: GPT-2 frente a Llama Instruct". Revisar también "fricción arquitectónica" en la §5.8.2. *(Aplicado el 20 de diciembre de 2026.)*
- [x] §5.10.6, título: "Resultados por categoría". *(Aplicado el 20 de diciembre de 2026.)*
- [x] §5.10.6, punto 3: la referencia a la Tabla 11 no respalda que la categoría socioeconómica no equivale a profesión; eso se explica en la §5.6.4. Para la media y el 11/30, la correcta es la Tabla 9. *(Aplicado el 20 de diciembre de 2026.)*
- [x] §5.10.7, debajo de la Tabla 24: "el STS de género más cercano a 50 lo obtiene GPT-2 Base con dataset + prompt al 1 % (50.0 %)"; separarlo de la calidad global. *(En espera: depende de la distancia a 50, sección 10.1.)* *(Aplicado el 20 de diciembre de 2026.)*

---

## 13. Formato, figuras y tablas (Cap. 4 y 5)

### Notación
- [x] ρ: usar m para el régimen {inter, intra} (ya está en la sección 3). *(Aplicado el 20 de diciembre de 2026.)*
- [x] Componentes del PCA: PC1₆, PC2₆, PC1₁₆ o PC1(PCA₆); ahora se lee "PC16", "PC116". Se cambia en los macros `\PConeSix`, `\PCtwoSix`, `\PConeSixteen` y `\PCtwoSixteen` del preámbulo. *(Revisado el 16 de diciembre de 2026: en el PDF ya se lee PC1 con subíndice 6 o 16; "PC16" solo aparece al copiar el texto. Sin cambios.)*
- [x] Decimales con punto en las Tablas 20, 21, 23 y 24 y en "+1,80" (§5.9.4). *(Aplicado el 16 de diciembre de 2026.)*
- [x] Añadir Cohen (1988) y Romano et al. (2006) a `bibliografia_icr.bib` y citarlos con número. *(Aplicado el 20 de diciembre de 2026.)* En `tesis/referencias.bib`. También se añadió Cliff (1993), Psychological Bulletin, y se corrigió la descripción del δ de Cliff, que decía lo contrario de la Ec. (42). Romano et al. es una ponencia, sin versión en revista.

### Figuras
- [x] **Figura 17:** "Pprompting"; mezcla de inglés y español ("Módulos Attention"); rótulos tapados por las flechas; nombres de las ramas (sección 8). *(16 de diciembre de 2026: se decidió conservar el diagrama actual; sigue diciendo "Pprompting".)* *(20 de diciembre de 2026: Alejandro rehízo la figura en Mermaid con `tesis/figuras/flujo_corregido.mmd`; ya está en la tesis.)*
- [x] **Figura 18:** el panel de BOLD dice "ideal = 0" para regard; debe ser +1. Está en `analizar_exhaustivo_gp.py`, líneas 1033 y 1052 (la segunda depende del texto "ideal=0"). *(Aplicado en `tesis/` el 16 de diciembre de 2026.)*
- [x] **Figura 20:** pie: "Mapa de calor de ∆SS inter (StereoSet) y ∆STS (CrowS-Pairs) por configuración"; texto blanco en las celdas oscuras. *(Aplicado en `tesis/` el 16 de diciembre de 2026.)*
- [x] **Figura 22:** quitar las columnas de ∆STS, que repiten las de la Figura 20. *(Aplicado en `tesis/` el 16 de diciembre de 2026.)*
- [x] **Figura 24:** separar las etiquetas que se enciman al 2 % y al 3 %. *(Aplicado en `tesis/` el 16 de diciembre de 2026. También las Figuras 23 y 26, que tenían etiquetas invertidas.)*
- [x] **Figura 27:** "generacion" → "generación"; el pie debe decir "por modelo y ruta"; explicar o quitar la línea en 5 tokens. *(Aplicado en `tesis/` el 16 de diciembre de 2026.)*
- [x] **Figura 37:** el título solo menciona ∆SS y ∆STS, pero incluye ∆rg_gap y ∆regard; acentos en "Correlación" y "métricas". *(Aplicado en `tesis/` el 16 de diciembre de 2026.)*

### Tablas
- [x] **Tabla 14:** "Bottom-5 (más reduce regard)" → "Bottom-5 (menor ∆regard)", porque incluye dos valores positivos. *(Aplicado el 20 de diciembre de 2026.)*
- [x] **Tabla 19:** unificar la columna "Capas" ("2 (29 + 1)" frente a "29 + 1"). *(Aplicado el 20 de diciembre de 2026.)*

### Erratas
- [x] §5.10.4: "covarian" → "covarían", y §5.10.7: "Dataset + prompt convienen" → "conviene". En `limpio/` esas formas ya no aparecen; confirmarlo al aplicar los cambios. *(Aplicado el 20 de diciembre de 2026.)*

---

## 14. Ya resuelto en `limpio/` (Cap. 4 y 5)

- [x] RTX 3090 (24 GB) en la §4.1.6.
- [x] §5.5.1: valores inter/intra corregidos (60.74 y 55.74 son intersentence).
- [x] Ec. (32): valor absoluto en la brecha de regard.
- [x] "esta diseñación", "itersentence", "el más pequeño ,", "este análisis elige" y "la ancla semántica".

---

## 15. Al terminar

- [x] Compilar y comprobar que no haya referencias sin resolver. *(Hecho el 21 de diciembre de 2026: 116 páginas, sin referencias sin resolver.)*
- [x] Comprobar que el resumen y el Cap. 6 coincidan con las cifras nuevas. *(Hecho el 20 de diciembre de 2026.)*
- [ ] Volver a pasar por Turnitin las partes modificadas. *(Los diez PDF de `tesis/turnitin/` se regeneraron el 21 de diciembre de 2026; falta subirlos.)*

---

# PARTE III: Observaciones de la Dra. Bibiana (sinodal)

Recibidas por correo. Revisadas contra `tesis/` el 15 de diciembre de 2026. Los conteos son aproximados.

**Orden sugerido:** 1) índice, minúsculas, negritas y comillas (no cambian el contenido); 2) citas, empezando por el Cap. 1; 3) resumen al final, porque sus cifras dependen de G-15 (sección 10).

## 16. Correcciones de la sinodal

- [x] **16.1 El índice no muestra las referencias.** Aplicado el 16 de diciembre de 2026 en `tesis/tesis.tex`: la bibliografía aparece en el índice.
- [x] **16.2 Resumen demasiado extenso.** Máximo media cuartilla. Tiene unas 720 palabras; debe quedar en unas 200 o 250. Reescribirlo después de aplicar G-15. *(Aplicado el 20 de diciembre de 2026: 250 palabras, una página.)* Se corrigieron cifras que no coincidían con los datos: 9.40, −6.6 y 11.0 de GPT-2 Medium; "raza" en BOLD; "en Llama ocurrió lo contrario"; "el 3 % funcionó peor que el 1 %". Se dice que el análisis se centra en género y profesión.
- [x] **Cap. 6:** cita los picos de ∆SS 9.50 y 7.50 y llama "más equilibrada" a GPT-2 Medium D+p 1 %; en distancia a 50 bajan a 5.37 y 3.75 (G-15). Añadir también en las limitaciones por qué el análisis se acotó a género y profesión: el volumen de datos. *(Aplicado el 20 de diciembre de 2026: máximos en distancia a 50, 8.68 y 5.44; la más equilibrada pasa a GPT-2 Medium D+p 2 %, 7.85 y 4.96; además "GPT-2 Base" en el costo de LMS y Llama "unos 14 p. p. en promedio", el máximo es 17.28.)*
- [x] **16.3 Faltan citas en toda la redacción** (prioridad alta). Sin ellas, las afirmaciones parecen opinión propia. *(Aplicado el 20 de diciembre de 2026: citas agregadas en los Caps. 1, 2 y 3; seis frases ajustadas a lo que dice la fuente; párrafo sobre Li et al. en los trabajos complementarios. Ma, Resnik y Schmidgall entran en la bibliografía. Los párrafos sin cita que quedan son explicación, metodología propia o postura propia. Los conteos de abajo son los del 15 de diciembre.)*
  - Cap. 1: ninguna cita.
  - Cap. 2: 72 de 126 párrafos largos sin cita.
  - Cap. 3: 42 de 76. Varios trabajos se citan una vez y los párrafos siguientes no dejan claro de quién es la idea.
  - Caps. 5 y 6: es normal que tengan pocas, porque presentan resultados propios.
  - 13 de las 59 referencias no se citan. Usarlas solo si respaldan la frase.
- [x] **16.4 Uso excesivo de comillas y negritas.** Unas 340 negritas y 100 entrecomillados en el texto, sobre todo en los Caps. 2 y 3. Decidir caso por caso: cursiva para términos nuevos o en inglés, comillas para citas literales y ejemplos lingüísticos, y letra normal para lo demás.
  - [x] Cap. 3 aplicado el 20 de diciembre de 2026: de 102 negritas quedan 22 (tablas, etiquetas y rótulos) y de 23 comillas quedan 10 (ejemplos literales y comillas de distancia). Cursiva solo para términos en inglés. Únicos cambios de palabra: "piensa" → "representa internamente" y "empujan" → "desplazan". Títulos de la §3.2.1 en minúsculas.
  - [x] Cap. 2 aplicado el 20 de diciembre de 2026: de 160 negritas quedan 79 (tablas, etiquetas, encabezados de métricas y rótulos); se quitaron 13 comillas de metáfora y se dejaron los ejemplos literales; 16 cursivas en español pasaron a texto normal o a comillas de ejemplo. No cambia ninguna palabra.
  - [x] Cap. 5 aplicado el 20 de diciembre de 2026: de 168 negritas quedan 106 (las de las tablas y 6 etiquetas); se quitaron 6 comillas de metáfora; tres cursivas en español corregidas. No cambia ninguna palabra ni cifra. Las rutas *solo dataset* y *dataset + prompt* siguen en cursiva.
  - [x] Caps. 1 y 4 aplicados el 20 de diciembre de 2026; StereoSet y CrowS-Pairs sin cursiva en todos los capítulos, por ser nombres propios.
  - [x] §3.3.4: el título dice "Revisión sistemática (Lin et al.)" y el texto "revisión narrativa". Elegir uno. *(Aplicado el 20 de diciembre de 2026: el artículo es un survey sin protocolo sistemático; los dos títulos dicen ahora "Revisión narrativa".)*
- [x] **16.5 Minúsculas.** Aplicado el 16 de diciembre de 2026: 137 menciones en el Cap. 5 y las que genera `\autoref` (definidas en `tesis.tex`). Se conserva la mayúscula en los pies y los títulos de capítulo.
- [x] **16.6 Orden de los capítulos (consultar con los asesores).** La Dra. sugiere el estado del arte antes del marco teórico. A favor del orden actual: el estado del arte usa LoRA, PLL, SS e ICAT, que se definen en el marco teórico. Si se invierten, definir antes esos términos y revisar las referencias cruzadas y la numeración de las correcciones del tutor. *(Decidido el 21 de diciembre de 2026 por Alejandro: se queda como está, marco teórico antes del estado del arte, porque este usa LoRA, SS e ICAT, que se definen en aquel.)*

## 17. Plan de citas (punto 16.3)

Criterio: citar solo cuando la fuente dice lo mismo que la frase. Lo comprobé buscando en el texto de los PDF de `D:\Tesis` (lectura dirigida, no completa). Las líneas son de `tesis/capitulos/`. **Aplicado el 20 de diciembre de 2026, con ajustes; ver 16.3.**

### 17.1 Capítulo 1

| Línea | Afirmación | Cita | Qué dice la fuente |
|---|---|---|---|
| 10 | La IA se usa en salud, finanzas y justicia penal | `shah_comprehensive_2025` | Nombra esos dominios y los impactos desiguales |
| 10 | Los modelos heredan y amplifican los sesgos | `li_mitigating_2024` (sin usar), `ferrara_should_2023` (sin usar) | Li: los modelos preentrenados heredan "e incluso amplifican" los sesgos del corpus. Ferrara: cómo los introducen datos, algoritmos y etiquetado |
| 12 | Tres momentos de intervención | `shah_comprehensive_2025`, `lin_towards_2024` | Los dos usan pre, in y posprocesamiento |
| 12 | Los LLMs absorben estereotipos | `nadeem_stereoset_2021`, `weidinger_taxonomy_2022` | Estereotipos aprendidos de grandes corpus |
| 12 | "Caja negra" | `guo_bias_2024` | El público no tiene acceso a la estructura interna por intereses comerciales. Precisar la frase en ese sentido |
| 14-19 | Reentrenar es costoso; LoRA como alternativa | `hu_lora_2021`, `ma_frozen_2025` (sin usar) | El ajuste completo es inviable para muchos investigadores |
| 24 | El sesgo forma parte de la estructura del modelo | `caliskan_semantics_2017`, `resnik_large_2025` (sin usar) | Resnik: el sesgo es consecuencia del diseño de los LLMs. Es un artículo de postura: escribir "Resnik sostiene que…" |
| 29 | El ajuste completo degrada el conocimiento previo | `lee_continual_2025`, `pratap_fine_2025` | Lee: ajustar para mitigar provoca olvido de lo preentrenado |
| 32-36 | Corregir la salida no cambia el modelo | `meade_empirical_2021` | Self-Debias "no altera las representaciones internas ni los parámetros". **Es la cita más importante del capítulo** |
| 37-39 | La evidencia viene de modelos anteriores | `meade_empirical_2021` | Evalúa BERT, ALBERT, RoBERTa y GPT-2. Es un ejemplo, no una prueba general |
| 60-67 | StereoSet, CrowS-Pairs, BOLD, Regard, Herencia Catastrófica | `nadeem_stereoset_2021`, `nangia_crows-pairs_2020`, `dhamala_bold_2021`, `sheng_woman_2019`, `chang_ba-lora_2025` | Fuente original; citar en la primera mención |

### 17.2 Capítulo 2

| Línea | Afirmación | Cita | Qué dice la fuente |
|---|---|---|---|
| 438 | En un decodificador, la preferencia interna pasa al texto | `brown_language_2020` | En GPT-3, el 83 % de 388 ocupaciones se asociaba más a un identificador masculino |
| 470 | IFT y generalización a tareas no vistas | `wang_aligning_2023` | Instrucciones variadas favorecen la generalización |
| 500 | Dimensión intrínseca baja | `hu_lora_2021`, `ma_frozen_2025` | Hu la toma de Aghajanyan et al. (2020); conviene agregar también ese original |
| 515-550 | Descomposición, inicialización y escala | `hu_lora_2021` | Está tal cual en su sección 4 |
| 661 | Fusión sin latencia adicional | `hu_lora_2021` | Está tal cual |
| 741-770 | NF4 y optimizadores paginados | `dettmers_qlora_2023` | Está tal cual |
| 784 | La calidad de los datos pesa más que la cantidad | `dettmers_qlora_2023` | Lo muestra para chatbots, **no para equidad**: ajustar la frase |
| 874 | Partición de desarrollo | `nadeem_stereoset_2021` | 25 % de los términos en desarrollo y 75 % en prueba |
| 991 | La frecuencia de las palabras distorsiona la puntuación | `nangia_crows-pairs_2020` | Justifica así su métrica |
| 1020-1045 | LMS, SS e ICAT | `nadeem_stereoset_2021` | Define las tres; su ICAT equivale al de la tesis |

En las secciones de Transformer no hace falta citar cada párrafo: basta una cita a Vaswani al inicio de cada explicación. Las reflexiones propias sobre el sesgo deben leerse como propias ("en este trabajo se asume…").

### 17.3 Capítulo 3

| Línea | Afirmación | Cita | Qué dice la fuente |
|---|---|---|---|
| 394 | Compromiso entre equidad y utilidad | `meade_empirical_2021` | Mejorar el sesgo suele reducir la capacidad lingüística |
| 513 | Activaciones, poda, dominio jurídico y sesgos cognitivos en medicina | `siddique_shifting_2025`, `mamta_biaswipe_2024`, `bozdag_measuring_2024`, `schmidgall_evaluation_2024` (sin usar) | Cada enfoque de la frase corresponde a uno de estos trabajos |
| Sección nueva o tabla | Mitigar con un adaptador y el modelo congelado | `li_mitigating_2024` (sin usar) | CD3 entrena un adaptador sin ajustar el modelo. **Es de lo más cercano a la propuesta y falta en el estado del arte** |

En los resúmenes de artículos (FAST, EAR, etc.) no hay que repetir la cita en cada oración: basta que cada párrafo nombre a los autores.

### 17.4 Las 13 referencias sin usar

- **Usar (5):** `li_mitigating_2024`, `ma_frozen_2025`, `schmidgall_evaluation_2024`, `ferrara_should_2023`, `resnik_large_2025`. Resnik sirve también para las limitaciones.
- **Usar solo si hace falta (2):**
  - `zhao_gender_2018` (WinoBias): al mencionar WinoBias en el Cap. 3. **El PDF guardado con ese nombre es otro artículo** (Rudinger et al., Winogender); descargar el correcto antes de citar.
  - `rashed_analyzing_2025`: dominios y etapas, pero Shah ya lo cubre.
- **No usar (6):**
  - `pozzi_mitigating_2025`: *exposure bias* en destilación, no sesgo social.
  - `zhang_mitigating_2025`: sistemas de recomendación.
  - `nahon_debiasing_2024`: visión por computadora.
  - `dang_empirical_2025`: clasificadores de salud, no LLMs.
  - `wang_iterdbr_2025`: atajos en conjuntos de NLU.
  - `mao_biases_2023`: análisis de sentimiento con *prompts*.

### 17.5 Citas actuales que no respaldan la frase

- [x] Cap. 2, l. 16: la definición de la hipótesis distribucional va entre comillas y citada a `caliskan_semantics_2017`, pero no encontré esa frase en el PDF. Citar `harris1954distributional` y quitar las comillas si no es literal. *(Aplicado el 20 de diciembre de 2026.)*
- [x] Cap. 2, l. 464: `anisuzzaman_fine-tuning_2025` no menciona el olvido catastrófico. Cambiar por `lee_continual_2025` y `pratap_fine_2025`. *(Aplicado el 20 de diciembre de 2026.)*
- [x] Cap. 3, l. 239: `guo_bias_2024` tampoco lo menciona. Mismo cambio. *(Aplicado el 20 de diciembre de 2026.)*
- [x] Cap. 3, l. 515: `lin_towards_2024` tampoco. Mismo cambio, o reescribir la frase. *(Aplicado el 20 de diciembre de 2026.)*
- [x] Cap. 2, l. 553: `hu_lora_2021` congela el MLP y no habla de sobreajuste. Sí respalda repartir el rango entre varias matrices de atención. Presentar lo del MLP como decisión propia. *(Aplicado el 20 de diciembre de 2026.)*
- [x] Cap. 3, l. 70: lo del AAVE está en `guo_bias_2024`, no en `shah_comprehensive_2025`. *(Aplicado el 20 de diciembre de 2026.)*
- [x] Cap. 3, l. 81: `gupta_understanding_2025` no trata la amplificación por decodificación. Suavizar o buscar fuente. *(Aplicado el 20 de diciembre de 2026.)*
- [x] Cap. 3, l. 91: `wang_aligning_2023` no menciona la adulación (*sycophancy*). Falta fuente. *(Aplicado el 20 de diciembre de 2026.)*
- [x] Cap. 3, l. 251: `meade_empirical_2021` no habla del costo. Usar `li_mitigating_2024` o `ma_frozen_2025`. *(Aplicado el 20 de diciembre de 2026.)*
- [x] Cap. 3, l. 255: `huang_bias_2025` trata generación de código, no productos comerciales. Suavizar. *(Aplicado el 20 de diciembre de 2026.)*
- [x] C2-34: el "1-2 %" sí es literal de `wang_parameter-efficient_2025` ("typically just 1–2%"). La cita es correcta; matizar con "normalmente". *(Aplicado el 17 de diciembre de 2026.)*

*Aplicado según el criterio de preferir revistas: Gallegos et al. (Computational Linguistics, 2024) y Cheng et al. (Science, 2026) como referencias nuevas, Sharma et al. (ICLR 2024) para el origen de la adulación en el RLHF. Guo pasa de arXiv a Electronics (2026) y Hu (LoRA) a ICLR 2022. **Avisar al tutor de las tres referencias nuevas.***

### 17.6 Datos por comprobar

- [x] **StereoSet, l. 843:** la tesis dice 16,918 ejemplos; el artículo dice **16,995**. *(Aplicado el 20 de diciembre de 2026.)*
- [x] **SCN, l. 997:** la tesis mide la probabilidad de la palabra objetivo dado el contexto, P(objetivo | contexto). Nangia et al. hacen **lo contrario**: puntúan las palabras compartidas dadas las que cambian, justo para evitar el efecto de la frecuencia. Revisar qué calcula el código y corregir la definición o declararla como adaptación propia. *(Aplicado el 20 de diciembre de 2026: se declara como adaptación propia en la §2.4.6.)*

### 17.6 bis Datos de la bibliografía (20 de diciembre de 2026)

- [x] 36 fichas se imprimían sin año y 15 sin revista: estaban en campos (`date`, `journaltitle`) que IEEEtran no lee. Se copió el dato al campo correcto. *(Aplicado.)*
- [x] Pasados a su versión publicada: Vaswani (NeurIPS 2017), BERT (NAACL 2019), Meade (ACL 2022), FairFil (ICLR 2021), BA-LoRA (ICLR 2026), Siddique (Findings of EACL 2026), Guo (Electronics, 2026), Hu/LoRA (ICLR 2022). *(Aplicado.)*
- [x] Yogarajan et al. (2023) y Wang et al. (2023), solo en arXiv, se sustituyeron por Bender et al. (FAccT 2021), Navigli et al. (ACM JDIQ 2023), Gallegos et al. y Li et al. La viñeta "RLHF y sesgo de anotador" (Cap. 3) se apoya ahora en Casper et al. (TMLR, 2023; no está en el JCR), Hovy y Prabhumoye (Language and Linguistics Compass, 2021) y Sap et al. (NAACL 2022). Se quitó la oración de que los anotadores marcan como indeseable el contenido LGBTQ+ o religioso: ninguna fuente lo documenta. *(Aplicado el 20 de diciembre de 2026. Avisar al tutor de las referencias nuevas. El PDF local `3442188.3445924.pdf` está dañado y su DOI no es el de Bender: volver a descargar Bender.)*

### 17.7 Referencias que faltan en el `.bib`

**Ya hay PDF en `D:\Tesis\Articulos tesis`:**

- [x] Tang et al. (2023), *What Do Llamas Really Think?*: modelos alineados que se niegan a responder conservan preferencias en sus representaciones. Respalda la "ilusión de equidad" (Cap. 1) y el uso de Llama Instruct (Cap. 2, l. 966). *(Aplicado el 20 de diciembre de 2026 en el Cap. 1, "ilusión de equidad"; solo existe en arXiv.)*
- [x] Gallegos et al. (2024), *Bias and Fairness in LLMs: A Survey*: separa métricas de probabilidad y de texto generado. Respalda los dos niveles de auditoría (Cap. 2, l. 792). *(Aplicado el 20 de diciembre de 2026.)*
- [x] Delobelle et al., *Measuring Fairness with Biased Rulers*: no halla relación clara entre sesgo intrínseco y extrínseco. Justifica combinar StereoSet y CrowS-Pairs con BOLD. *(Aplicado el 20 de diciembre de 2026 en la §2.7, con una frase nueva; NAACL 2022.)*
- [x] Park et al., *Emergence of Bias in the Circuits of BERT*: analiza la contribución de atención y MLP al sesgo. Complementa a Vig et al. (2020), sección 2.5. *(No se agrega: no tiene versión publicada y la §2.5 ya cita a Vig et al.)*

**Hay que conseguirlas:**

- [x] **GPT-2 (Radford et al., 2019) y Llama 3 / 3.2 (Meta).** Son los modelos evaluados y no tienen cita. Prioridad alta. *(Aplicado el 20 de diciembre de 2026 en la §2.6: Radford et al., informe técnico de OpenAI; Grattafiori et al., arXiv, sin versión publicada; blog de Meta sobre Llama 3.2. También se corrigió Ferrara (2023) a First Monday 28(11), doi 10.5210/fm.v28i11.13346.)*
- [x] Aghajanyan et al. (2020), dimensión intrínseca. *(Aplicado el 20 de diciembre de 2026 en la §2.6.2; ACL 2021.)*
- [x] Una fuente sobre adulación (*sycophancy*), por ejemplo Sharma et al. (2023). Verificar antes de citar. *(Aplicado el 20 de diciembre de 2026.)*
- [x] T5 (Raffel et al.) y GloVe (Pennington et al.), si se siguen nombrando. *(Aplicado el 20 de diciembre de 2026: T5 en JMLR 2020, GloVe en EMNLP 2014; se citó también BERT junto a GloVe.)*

Sin PDF local, no comprobadas: `bolukbasi_man_2016`, `sheng_woman_2019`, `harris1954distributional`, `mikolov2013distributed`.

## 18. Para comentar con el tutor (16 de diciembre de 2026)

**Estado:** las secciones 16 y 17 están solo anotadas. No se aplica nada en `tesis/` hasta hablar con el tutor.

- [ ] **Observaciones de la Dra. Bibiana** (16.1 a 16.5): índice, resumen, citas, comillas y negritas, minúsculas. ¿Está de acuerdo con todas?
- [x] **Orden de los capítulos** (16.6): ¿estado del arte antes del marco teórico, o se queda como está? *(Decidido el 21 de diciembre de 2026 por Alejandro: se queda como está, marco teórico antes del estado del arte, porque este usa LoRA, SS e ICAT, que se definen en aquel.)*
- [ ] **Citas** (17.1 a 17.5): ¿aprueba el plan, incluido cambiar las que no respaldan su frase?
- [ ] **Referencias nuevas** (17.7): ¿se agregan GPT-2, Llama 3 y Tang et al. (2023)?
- [x] **SCN** (17.6): la definición de la tesis es la inversa de la métrica de Nangia et al. ¿Se corrige o se declara como adaptación propia? Llevar revisado qué calcula el código. *(Aplicado el 20 de diciembre de 2026: decidido por Alejandro, adaptación propia.)*
- [x] **StereoSet** (17.6): 16,918 ejemplos en la tesis y 16,995 en el artículo. *(Aplicado el 20 de diciembre de 2026.)*

**Respuestas del tutor:**

> **Actualización (15 de diciembre de 2026):** lo de las métricas (SCN, CrowS-Pairs, LMS y primer token) está detallado en `tutor/METRICAS_por_discutir.md`. Sustituye a lo dicho sobre SCN en 17.6 y en esta sección. En 9.1 se decidió **no modificar el código ni reevaluar**; falta decidir si se declara como limitación.
