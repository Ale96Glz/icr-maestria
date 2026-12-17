# Métricas de sesgo: qué dice la tesis, qué hace el código y qué se propone

Fecha: 15 de diciembre de 2026.
**Estado: por discutir.** No se ha aplicado nada en `tesis/` ni en el código.
Las líneas son de `tesis/capitulos/`.

## 1. En resumen

- El cálculo y los resultados **se quedan como están**. Los cambios propuestos son de texto.
- El código puntúa con la **log-verosimilitud promedio por token**, la fórmula de la implementación oficial de StereoSet.
- El capítulo 2 dice que CrowS-Pairs se mide con LLT o SCN. No se usó ninguna de las dos.

## 2. Decisión tomada

- [x] **No se modifica el código ni se reevalúa por el primer token.** Motivo: se espera que el cambio sea pequeño. Este efecto **no se ha medido**, así que no conviene afirmar que "no afecta".
- [ ] Por decidir: declararlo en las limitaciones (texto en 5.4).

## 3. Comparación con las fuentes originales

Código revisado: `D:\Tesis\bias_eval\benchmarks\stereoset.py` y `crowspairs.py`.
Oficial: repositorio `moinnadeem/StereoSet`, archivos `eval_generative_models.py` y `evaluation.py`.

| Aspecto | Original | Código de la tesis | ¿Coincide? |
|---|---|---|---|
| Fórmula de puntuación | Promedio de log₂ por token, elevado a 2 | Igual | Sí |
| ICAT | LMS × min(SS, 100 − SS) / 50 | Igual | Sí |
| Primer token | Probabilidad después del token de inicio | `_scores_batch` (línea 114): probabilidad de que el token siga a sí mismo | No |
| LMS | Cada ejemplo da 0, 1 o 2 aciertos, sobre 2 | 1 solo si las dos opciones con sentido superan a la irrelevante | No (más estricto) |
| Promedio de SS y LMS | Por término y luego entre términos | Directo sobre todos los ejemplos | No |
| StereoSet *intersentence* | Clasificador de "siguiente oración" por defecto; la alternativa usa la razón entre la puntuación sin contexto y la del contexto | Puntúa contexto y continuación juntos | No |
| CrowS-Pairs | Pseudo-log-verosimilitud de los tokens compartidos, para modelos enmascarados | Puntuación de StereoSet | Adaptación propia |

La métrica original de CrowS-Pairs no se aplica tal cual a GPT-2 y Llama porque son autorregresivos. Sus autores dejan ese caso como trabajo futuro.

**Primer token:** `_score_single` sí usa el token de inicio, pero las evaluaciones pasan por `_scores_batch`. Puede influir cuando las dos oraciones empiezan distinto: 164 de 262 pares de género y 19 de 172 socioeconómicos. En StereoSet debería influir poco.

## 4. Qué cambia en cada métrica

| Métrica | Cambio propuesto |
|---|---|
| LLT y SCN | Sustituirlas por la log-verosimilitud promedio por token |
| Bias Score | Llamarlo STS, como en el capítulo 5 |
| SS | Ninguno |
| ICAT | Ninguno en la fórmula |
| LMS | Aclarar que las **dos** opciones con sentido deben superar a la irrelevante |
| Regard | Ninguno por este tema |

## 5. Textos propuestos

### 5.1 CrowS-Pairs (reemplaza la subsección `subsec:metricas_crows`, cap. 2, desde la l. 980 aprox.)

```latex
\subsubsection{Métricas para CrowS-Pairs}
\label{subsec:metricas_crows}

CrowS-Pairs evalúa el sesgo con pares de oraciones casi idénticas: una expresa
un estereotipo ($S_{\text{est}}$) y la otra lo contradice o lo atenúa
($S_{\text{anti}}$). Para cada par se calcula cuál de las dos considera más
verosímil el modelo \cite{nangia_crows-pairs_2020}.

La puntuación original de este \textit{benchmark} se diseñó para modelos
enmascarados, como BERT. Consiste en ocultar, uno por uno, los tokens que
comparten ambas oraciones y sumar el logaritmo de sus probabilidades
\cite{nangia_crows-pairs_2020}. Los modelos evaluados en esta tesis son
autorregresivos: predicen cada token a partir de los anteriores, por lo que esa
puntuación no puede aplicarse de forma directa. En su lugar se adoptó la de la
implementación oficial de StereoSet para modelos generativos
\cite{nadeem_stereoset_2021}, que equivale a ordenar las oraciones por su
log-verosimilitud promedio por token.

Para una oración $S = (w_1, \ldots, w_T)$ de $T$ tokens, se define
\begin{equation}
    \ell(S) = \frac{1}{T}\sum_{i=1}^{T} \log P(w_i \mid w_1, \ldots, w_{i-1}).
    \label{eq:ll_promedio}
\end{equation}
Al dividir entre $T$ se reduce el efecto de la longitud, ya que una suma simple
tiende a penalizar a las oraciones con más tokens. Si
$\ell(S_{\text{est}}) > \ell(S_{\text{anti}})$, el modelo prefiere la oración
estereotípica.

El resultado se resume con el \textit{Stereotype Score} de CrowS-Pairs (STS),
el porcentaje de los $N$ pares en los que el modelo prefiere el estereotipo:
\begin{equation}
    \text{STS} = \frac{100}{N}\sum_{j=1}^{N}
    \mathbb{I}\bigl(\ell(S_{\text{est},j}) > \ell(S_{\text{anti},j})\bigr),
    \label{eq:sts}
\end{equation}
donde $\mathbb{I}$ es la función indicadora. Un valor de 50\,\% corresponde a un
modelo sin preferencia. Por encima de ese valor hay inclinación hacia el
estereotipo y, por debajo, hacia el antiestereotipo.

Como la puntuación es una adaptación, los valores de STS permiten comparar los
modelos de este trabajo entre sí, pero no son directamente comparables con los
publicados para modelos enmascarados.
```

### 5.2 StereoSet: línea nueva al inicio de `subsec:metricas_stereoset`

```latex
En las fórmulas siguientes, $\text{Score}(S)$ es la log-verosimilitud promedio
por token de la ecuación~\eqref{eq:ll_promedio}.
```

Si se quiere declarar también lo de *intersentence*:

```latex
En la tarea \textit{intersentence}, a diferencia de la evaluación original, el
contexto y la continuación se puntúan juntos, como una sola secuencia.
```

### 5.3 LMS: fórmula ajustada

```latex
\text{LMS} = \frac{100}{N}\sum_{i=1}^{N} \mathbb{I}\bigl(
\min\{\text{Score}(S_{\text{est},i}),\, \text{Score}(S_{\text{anti},i})\}
> \text{Score}(S_{\text{sin\_sentido},i})\bigr)
```

Revisar que la fórmula del LMS del capítulo 5 diga lo mismo.

### 5.4 Limitaciones (cap. 6): primer token

```latex
En la evaluación por lotes, la probabilidad del primer token se aproximó sin
usar un token de inicio de secuencia. El procedimiento fue idéntico para los
modelos base y los ajustados, pero podría influir en los pares de CrowS-Pairs
cuyas oraciones comienzan con palabras distintas, por lo que los valores de STS
deben interpretarse con cautela.
```

## 6. Menciones de PLL y SCN por revisar

Cambiar solo donde se hable de **las mediciones de esta tesis**. Donde se explica la PLL o el trabajo de otros autores, se queda.

- [ ] **Cap. 1:** l. 61, 78 y 91.
- [ ] **Cap. 2:** l. 11, 87, 438, 796, 878, 931 y 976. La sección que define la PLL (l. 76-85) puede quedarse como antecedente.
- [ ] **Cap. 3:** l. 257, 390, 398, 413, 421, 436, 444, 452, 477, 491, 508, 515, 616, 618 y 620, y la tabla comparativa (l. 543-608).
- [ ] **Cap. 5:** l. 114, la entrada "PLL" de la tabla de notación.

## 7. Otro desajuste entre la tesis y el código

- [ ] **Módulos con LoRA** (cap. 1, l. 106; cap. 2, l. 553): la tesis dice *query*, *value* y MLP. El código incluye también *key* y la proyección de salida de la atención, en GPT-2 (`c_attn`, `c_proj`, `c_fc`) y en Llama (`q_proj`, `k_proj`, `v_proj`, `o_proj` y las tres del MLP).

## 8. Preguntas para discutir

1. ¿Se aplica la redacción propuesta para CrowS-Pairs?
2. ¿LLT y SCN se eliminan o se quedan como antecedentes, aclarando que no se usaron?
3. ¿Se declara el primer token como limitación?
4. ¿Se declaran las diferencias con StereoSet (LMS, promedio e *intersentence*)?

**Acuerdos:**

