# Informe de Laboratorio N°4: Temporal del Maule (Junio 2023)

* **Asignatura:** F-321 Computación Numérica - Universidad Católica del Maule.
* **Estudiante:** Ricardo Yañez y José Guerrero.
* **Fecha:** 10 - 12 de Diciembre de 2026.

##Pregunta 1: Reconstrucción de Datos Faltantes - Interpolación de Newton
**Script asociado:** 'src/p1_newton.py'
### 1.1 Tabla de Diferencias Divididas ($S = \{39, 42, 45, 51, 54\}$)
Para construir el polinomio interpolante de grado $n = 4$ que omite el nodo faltante $t = 48\text {h}$,
se emplea la definición recursiva de diferencias divididas de Newton:

$$f[x_i, x_{i+1}, \dots, x_{i+k}] = \frac{f[x_{i+1}, \dots, x_{i+k-1}]}{x_{i+k} - x_i}$$

A partir de los registros de 'data/lluvia_talca.csv' (exportados en 'results/p1_diferencias_divididas.csv'), se obtiene la siguiente tabla:

| $39.0$ | $74.4000$ | $0.900000$ | $-0.077778$ | $0.021296$ | $-0.002387$ |
| $42.0$ | $77.1000$ | $0.433333$ | $0.177778$ | $-0.014506$ | — |
| $45.0$ | $78.4000$ | $2.033333$ | $0.003704$ | — | — |
| $51.0$ | $90.6000$ | $2.066667$ | — | — | — |
| $54.0$ | $96.8000$ | — | — | — | — |

### 1.2 Elección de Fórmula (Progresismo vs. Regresiva) y Estimación de $P(48)$

* **Criterio de cercanía al punto de evaluación ($t = 48\text {h}$):**
    * Distancia al nodo inicial $x_0 = 39\text{h}$: $|48 - 39| = 9\text{h}$.
    * Distancia al nodo final $x_4 = 54\text{h}$: $|48 - 54| = 6\text {h}$.
    * Dado que $t = 48\text {h}$ se encuentra más próximo al extremo superior $x_4 = 54\text{h}$, resulta más conveniente aplicar la **fórmula de Newton regresiva**.
* **Planteamiento y reemplazo numérico (Newton Regresivo):**
    $$P_4(t) = f[x_4] + f[x_3, x_4](t - x_4)+ f[x_2, x_3, x_4](t - x_4)(t - x_3) + f
    [x_1, \dots, x_4]\prod_{k=2}^{4}(t- x_k) + f[x_0, \dots, x_4]\prod_{k=1}^{4}(t - x_k)$$

    Evaluando en $t = 48\text{h}$:
    $$P_4(48) = 96.8000 + (2.066667)(-6) + (0.003704)(-6)(-3) + (-0.014506)(-6)(-3)(3) + 
    (-0.002387)(-6)(-3)(3)(6)$$
    $$P_4(48) = 96.8000 - 12.4000 + 0.0667 - 0.7833 + 0.7733 = \mathbf{82.9100\text{mm}}$$

    * **Comparación entre fórmula progresiva y regresiva:**
    Al evaluar el polinomio de Newton progresivo en $t = 48\text{h}$ se obtiene exactamente el mismo valor:
    **$P_$(48) = 82.9100\text{mm}$**. El resultado no cambia porque, debido al **Teorema de Unicidad del Polinomio Interpolante**, 
    existe un único polinomio de grado menor o igual a $a$ que interpola los $5$ puntos distintos; las expresiones progresiva y regresiva corresponden únicamente a dos
    reordenamientos algebraicos distintos del mismo polinomio.
    ![Interpolación de Newton en Talca](results/p1_newton_interpolacion.png)

    ### 1.3 Estimación del Error Agregando el Nodo $t = 57\text{h}$
    Incorporando el sexto nodo $(x_5,, y_5) = (57.0, 102.2)$, la diferencia dividida de quinto orden resulta
    $f[x_0, x_1, x_2, x_3, x_4, x_5] = 0.00017147$. El error de truncamiento estimado se calcula mediante:
    $$R_4(48) \approx f[x_0, x_1, x_2, x_3, x_4, x_5] \prod_{i=0}^{4} (48 - x_i)$$

    Reemplazando los valores:
    $$\prod_{i=0} ^{4} (48 - x_i) = (48 - 39)(48 - 42)(48 - 45)(48 - 51)(48 - 54) = (9)(6)(3)(-3)(-6) = 2916.0000$$
    $$R_4(48) \approx 0.00017147 \times 2916.0000 = \mathbf{+0.5000\text{mm}}$$

    ### 1.4 Comparación con el Dato Real Recuperado ($P_{\text{real}}(48) = 82.400\text{mm}$)

    * **Error verdadero:** $E_t = P_{\text{real}}(48) - P_4(48) = 82.4000 - 82.9100 = \mathbf{-0.5100\text{mm}}$
    * **Error Absoluto:** $|E_t| = |82.4000 - 82.9100| = \mathbf{0.5100\text{mm}}$
    * **Error relativo porcentual:** $$|\varepsilon_t| = \frac{0.5100}{82.4000}\times 100\% = \mathbf{0.6189\%}$$

    * **Análisis de magnitud, signo e hipótesis teórica:**
    1. **Magnitud y signo:** La magnitud del error estimado ($0.5000\text{mm}$) reproduce, con notable precisión, la magnitud del error real ($0.5100\text{mm}$),
    presentando una discrepancia de apenas $0.0100\text{mm}$. Sin embargo, poseen **signos opuestos** ($+0.5000\text {mm}$ estimado frente a
    $-0.5100\text{mm}$ real, ya que el polinomio sobreestimó ligeramente la lluvia acumulada).
    2. **Hipótesis teórica incumplida:** La fórmula del residuo de Lagrange/Newton $R_n(t) = \frac{f^{(n+1)}(\xi)}{(n+1)!}\prod_{i=0}^{n} (t - x_i)$ exige que la función
    subyacente $P(t)$ sea suave y continuamente diferenciable hasta orden $5$ ($P \in C^5 [39, 57]$). En la realidad meteorológica,
    la precipitación acumulada responde a pulsos convectivos intermitentes 
    (entre $t = 45\text {h} $ y $t = 51\text{h} $ la tasa de lluvia sifre un quiebre abrupto), lo que provoca cambios de concavidad y oscilaciones en las derivadas
    superiores que invierten el signo de $f^{(5)}(\xi)$ entre $\xi_1 \in (39,54)$ y $\xi_2 \in (39, 57)$.
    ----

    ## Pregunta 2: Modelamiento de la Onda de Crecida — Vandermonde y Lagrange

**Script asociado:** `src/p2_vandermonde_lagrange.py`

### 2.1 Sistema Lineal $4 \times 4$ de Vandermonde ($S = \{0, 1, 2, 3\}$)

Para ajustar el polinomio cúbico $P_3(t) = a_3 t^3 + a_2 t^2 + a_1 t + a_0$ a los caudales diarios $(0, 1072.99)$, $(1, 3442.50)$, $(2, 5481.77)$ y $(3, 5210.95)$, se plantea el sistema matricial $A\mathbf{a} = \mathbf{b}$:

$$\begin{bmatrix}
0 & 0 & 0 & 1 \\
1 & 1 & 1 & 1 \\
8 & 4 & 2 & 1 \\
27 & 9 & 3 & 1
\end{bmatrix}
\begin{bmatrix}
a_3 \\ a_2 \\ a_1 \\ a_0
\end{bmatrix}
=
\begin{bmatrix}
1072.99 \\ 3442.50 \\ 5481.77 \\ 5210.95
\end{bmatrix}$$

Resolviendo mediante eliminación gaussiana con pivoteo parcial (verificado con `np.linalg.solve`), se obtienen los coeficientes exactos:

* $a_3 = -329.9750\text{ m}^3/(\text{s}\cdot\text{día}^3)$
* $a_2 = 824.8050\text{ m}^3/(\text{s}\cdot\text{día}^2)$
* $a_1 = 1874.6800\text{ m}^3/(\text{s}\cdot\text{día})$
* $a_0 = 1072.9900\text{ m}^3/\text{s}$

$$P_3(t) = -329.9750\,t^3 + 824.8050\,t^2 + 1874.6800\,t + 1072.9900\quad [\text{m}^3/\text{s}]$$

### 2.2 Verificación mediante Polinomio de Lagrange en $t = 2.5\text{ días}$

1. **Evaluación directa con Vandermonde:**
   $$P_3(2.5) = -329.9750(2.5)^3 + 824.8050(2.5)^2 + 1874.6800(2.5) + 1072.9900 = \mathbf{5758.8619\text{ m}^3/\text{s}}$$

2. **Evaluación mediante polinomios base de Lagrange $L_i(t) = \prod_{j \neq i} \frac{t - t_j}{t_i - t_j}$ en $t = 2.5$:**
   * $L_0(2.5) = \frac{(2.5-1)(2.5-2)(2.5-3)}{(0-1)(0-2)(0-3)} = \frac{-0.375}{-6} = 0.0625$
   * $L_1(2.5) = \frac{(2.5-0)(2.5-2)(2.5-3)}{(1-0)(1-2)(1-3)} = \frac{-0.625}{2} = -0.3125$
   * $L_2(2.5) = \frac{(2.5-0)(2.5-1)(2.5-3)}{(2-0)(2-1)(2-3)} = \frac{-1.875}{-2} = 0.9375$
   * $L_3(2.5) = \frac{(2.5-0)(2.5-1)(2.5-2)}{(3-0)(3-1)(3-2)} = \frac{1.875}{6} = 0.3125$

   $$P_3(2.5) = 1072.99(0.0625) + 3442.50(-0.3125) + 5481.77(0.9375) + 5210.95(0.3125) = \mathbf{5758.8619\text{ m}^3/\text{s}}$$

   Ambas formulaciones coinciden hasta la última cifra decimal, confirmando la unicidad del polinomio interpolante.

### 2.3 Estimación del Instante y Caudal Peak de Crecida ($P_3'(t) = 0$)

Derivando $P_3(t)$ e igualando a cero para hallar el extremo local:

$$P_3'(t) = 3a_3 t^2 + 2a_2 t + a_1 = -989.9250\,t^2 + 1649.6100\,t + 1874.6800 = 0$$

Aplicando la fórmula cuadrática se obtienen dos raíces: $r_1 = -0.7755\text{ días}$ (fuera del dominio de interés) y **$t^* = 2.4419\text{ días}$** (dentro de $[0, 3]$).

* **Fecha y hora aproximada del peak:** Partiendo de $t = 0$ (22 de junio a las 00:00 h), $2.4419\text{ días}$ equivalen a $2\text{ días} + 0.4419 \times 24\text{ h} = 2\text{ días y } 10.61\text{ h}$, es decir, el **24 de junio de 2023 a las 10:36 h**.
* **Caudal máximo estimado:**
  $$Q_{\max} = P_3(2.4419) = \mathbf{5764.2986\text{ m}^3/\text{s}}$$
* **Clasificación:** Este cálculo corresponde a una **interpolación**, puesto que el instante $t^* = 2.4419\text{ días}$ se ubica estrictamente dentro del intervalo delimitado por los nodos extremos $[0, 3]$.

### 2.4 Comparación con Polinomio de Grado 2 ($S = \{1, 2, 3\}$)

Ajustando una parábola $P_2(t) = b_2 t^2 + b_1 t + b_0$ a los nodos $t \in \{1, 2, 3\}$ se obtiene $P_2(t) = -1155.0450\,t^2 + 5504.4050\,t - 906.8600$, cuyo vértice ocurre en $t^* = -\frac{b_1}{2b_2} = \mathbf{2.3828\text{ días}}$ (exportado en `results/p2_peaks_crecida.csv`):

| Modelo Polinomial | Nodos Utilizados | Instante Peak $t^*$ $[\text{días}]$ | Fecha y Hora Aproximada | Caudal Peak $Q(t^*)$ $[\text{m}^3/\text{s}]$ | Tipo de Cálculo |
| **Cúbico $P_3(t)$** | $\{0, 1, 2, 3\}$ | $2.4419$ | 24 de junio, 10:36 h | $5764.2986$ | Interpolación |
| **Cuadrático $P_2(t)$** | $\{1, 2, 3\}$ | $2.3828$ | 24 de junio, 09:11 h | $5650.9958$ | Interpolación |

* **Interpretación física de las diferencias:** El modelo cúbico $P_3(t)$ incorpora la brusca aceleración inicial del caudal entre $t = 0$ y $t = 1$ (cuando el río pasa de $1072.99$ a $3442.50\text{ m}^3/\text{s}$), lo que captura la asimetría característica de un hidrograma real (rama ascendente más empinada que la recesión) y proyecta un peak $113.3028\text{ m}^3/\text{s}$ mayor y $1\text{ hora } 25\text{ minutos}$ más tardío que la parábola simétrica $P_2(t)$.

![Estimación del Peak de Crecida del Río Maule](results/p2_peak_crecida.png)

----

## Pregunta 3: Intensidad de Lluvia y Tasa de Crecida — Diferenciación Numérica

**Script asociado:** `src/p3_derivacion.py`

### 3.1 Intensidad Instantánea de Lluvia $P'(t)$ en Talca ($h = 3\text{ h}$)

Empleando la fórmula de diferencias finitas centradas de 3 puntos con orden de error $\mathcal{O}(h^2)$:

$$P'(t_i) \approx \frac{P(t_i + h) - P(t_i - h)}{2h}, \quad h = 3\text{ h}$$

Los resultados obtenidos (exportados en `results/p3_intensidad_lluvia.csv`) son:
| Tiempo $t$ $[\text{h}]$ | $P(t - 3)$ $[\text{mm}]$ | $P(t + 3)$ $[\text{mm}]$ | Cálculo Numérico | Intensidad $P'(t)$ $[\text{mm/h}]$ |
| $6$ | $1.4000$ | $23.6000$ | $(23.6 - 1.4) / 6$ | $3.7000$ |
| $18$ | $36.7000$ | $53.0000$ | $(53.0 - 36.7) / 6$ | $2.7167$ |
| $30$ | $55.8000$ | $70.7000$ | $(70.7 - 55.8) / 6$ | $2.4833$ |
| $54$ | $90.6000$ | $102.2000$ | $(102.2 - 90.6) / 6$ | $1.9333$ |
| $78$ | $122.7000$ | $149.7000$ | $(149.7 - 122.7) / 6$ | **$4.5000$** |

* **Instante de máxima intensidad:** Se registra en **$t = 78\text{ h}$** (25 de junio a las 06:00 h) con una intensidad promedio centrada de **$4.5000\text{ mm/h}$**.

### 3.2 Refinamiento en $t = 78\text{ h}$ con Paso $h = 1\text{ h}$

Utilizando los registros horarios adicionales $P(77) = 141.5\text{ mm}$ y $P(79) = 148.7\text{ mm}$ con $h = 1\text{ h}$:

$$P'(78) \approx \frac{P(79) - P(77)}{2(1)} = \frac{148.7 - 141.5}{2} = \mathbf{3.6000\text{ mm/h}}$$

* **Explicación de la diferencia respecto a $h = 3\text{ h}$ ($4.5000\text{ mm/h}$):** La estimación con $h = 3\text{ h}$ promedia la pendiente sobre una ventana amplia de $6\text{ horas}$ ($[75, 81]$), absorbiendo el aguacero torrencial ocurrido entre $t = 75$ y $t = 78\text{ h}$ (donde cayeron $25.5\text{ mm}$ en 3 horas, a razón de $8.5\text{ mm/h}$). 
En cambio, al reducir el paso a $h = 1\text{ h}$ ($[77, 79]$), la derivada captura con mayor fidelidad local que a las $78\text{ h}$ el núcleo más intenso ya había pasado y la lluvia comenzaba a declinar,
 además de disminuir el error de truncamiento teórico $\mathcal{O}(h^2)$ en un factor de $9$.

### 3.3 Caudal Volumétrico Precipitado sobre la Comuna de Talca

Dado que $1\text{ mm}$ de precipitación equivale a $1\text{ L/m}^2 = 0.001\text{ m}^3/\text{m}^2$, y la superficie urbana de Talca es $A = 232\text{ km}^2 = 2.32 \times 10^8\text{ m}^2$:

$$Q_{\text{lluvia}} = 4.5000\text{ mm/h} \times 0.001\text{ m/mm} \times (232 \times 10^6\text{ m}^2) = \mathbf{1\,044\,000.0000\text{ m}^3/\text{h}}$$

### 3.4 Tasa de Variación del Caudal $Q'(t)$ del Río Maule ($t = 1, \dots, 7\text{ días}$)

Aplicando diferencias finitas centradas con paso $h = 1\text{ día}$ mediante $Q'(t_i) \approx \frac{Q(t_i + 1) - Q(t_i - 1)}{2}$ (exportado en `results/p3_tasa_caudal.csv`):
| Tiempo $t$ $[\text{días}]$ | Fecha | $Q(t - 1)$ $[\text{m}^3/\text{s}]$ | $Q(t + 1)$ $[\text{m}^3/\text{s}]$ | Tasa $Q'(t)$ $[(\text{m}^3/\text{s})/\text{día}]$ |
| $1$ | 23-jun | $1072.99$ | $5481.77$ | **$+2204.3900$** |
| $2$ | 24-jun | $3442.50$ | $5210.95$ | $+884.2250$ |
| $3$ | 25-jun | $5481.77$ | $3530.83$ | $-975.4700$ |
| $4$ | 26-jun | $5210.95$ | $2414.46$ | **$-1398.2450$** |
| $5$ | 27-jun | $3530.83$ | $1980.53$ | $-775.1500$ |
| $6$ | 28-jun | $2414.46$ | $1658.59$ | $-377.9350$ |
| $7$ | 29-jun | $1980.53$ | $1457.81$ | $-261.3600$ |

* **Interpretación física de signos y magnitudes:**
  * **Crecida más rápida:** Ocurre en **$t = 1\text{ día}$** (23 de junio), con $Q'(1) = +2204.3900\text{ (m}^3/\text{s})/\text{día}$, reflejando el aporte masivo de escorrentía directa tras el inicio del temporal. 
  En $t = 2\text{ días}$ el caudal sigue subiendo ($Q' > 0$), pero desacelerando al acercarse al peak.
  * **Descenso (recesión) más rápido:** Ocurre en **$t = 4\text{ días}$** (26 de junio), con $Q'(4) = -1398.2450\text{ (m}^3/\text{s})/\text{día}$, instante en que se vacía rápidamente el almacenamiento superficial de la cuenca. 
  A partir de $t = 5\text{ días}$ el descenso se amortigua progresivamente debido al vaciado lento del flujo base subterráneo.

![Tasas de Variación de Lluvia y Caudal](results/p3_tasas_variacion.png)

----

## Pregunta 4: Volumen Total Evacuado por el Río Maule — Integración de Newton-Cotes

**Script asociado:** `src/p4_integracion.py`

Para cuantificar el volumen total evacuado $V = \int_{t_0}^{t_{12}} Q(t)\,dt$ entre el 22 de junio ($t = 0$) y el 4 de julio ($t = 12\text{ días}$), se dispone de $13$ nodos equiespaciados con paso $h = 1\text{ día} = 86\,400\text{ s}$ ($12$ subintervalos en total).


### 4.1 – 4.4 Aplicación de las Reglas Cerradas de Newton-Cotes por Bloques

1. **Regla del Trapecio ($12$ tramos de $1$ subintervalo):**
   $$V_T = \sum_{i=0}^{11} \frac{h}{2}\big[Q(t_i) + Q(t_{i+1})\big] = 2\,652\,254\,928.0000\text{ m}^3 = \mathbf{2652.2549\text{ Mm}^3}$$

2. **Regla de Simpson $1/3$ ($6$ bloques de $2$ subintervalos):**
   $$V_{S1/3} = \sum_{k=0}^{5} \frac{h}{3}\big[Q(t_{2k}) + 4Q(t_{2k+1}) + Q(t_{2k+2})\big] = 2\,666\,129\,184.0000\text{ m}^3 = \mathbf{2666.1292\text{ Mm}^3}$$

3. **Regla de Simpson $3/8$ ($4$ bloques de $3$ subintervalos):**
   $$V_{S3/8} = \sum_{k=0}^{3} \frac{3h}{8}\big[Q(t_{3k}) + 3Q(t_{3k+1}) + 3Q(t_{3k+2}) + Q(t_{3k+3})\big] = 2\,666\,214\,792.0000\text{ m}^3 = \mathbf{2666.2148\text{ Mm}^3}$$

4. **Regla de Newton-Cotes cerrada $n = 4$ / Boole ($3$ bloques de $4$ subintervalos):**
   $$V_{\text{NC4}} = \sum_{k=0}^{2} \frac{2h}{45}\big[7Q(t_{4k}) + 32Q(t_{4k+1}) + 12Q(t_{4k+2}) + 32Q(t_{4k+3}) + 7Q(t_{4k+4})\big] = 2\,659\,963\,276.8000\text{ m}^3 = \mathbf{2659.9633\text{ Mm}^3}$$

   | Método de Integración | Estructura de Bloques | Orden de Error | Volumen Evacuado $[\text{Mm}^3]$ |
| **Regla del Trapecio** | $12$ tramos ($n=1$) | $\mathcal{O}(h^2)$ | $2652.2549$ |
| **Regla de Simpson $1/3$** | $6$ bloques ($n=2$) | $\mathcal{O}(h^4)$ | $2666.1292$ |
| **Regla de Simpson $3/8$** | $4$ bloques ($n=3$) | $\mathcal{O}(h^4)$ | $2666.2148$ |
| **Newton-Cotes cerrada $n = 4$ (Boole)** | $3$ bloques ($n=4$) | $\mathcal{O}(h^6)$ | $2659.9633$ |

* **Discusión de precisión:** La Regla del Trapecio subestima el volumen en cerca de $13.9\text{ Mm}^3$ respecto a Simpson debido a que las cuerdas rectas cortan por debajo la zona cóncava hacia abajo del peak de crecida ($t \in [1, 3]$).
 Simpson $1/3$ y Simpson $3/8$ convergen prácticamente al mismo valor ($2666.13$ vs. $2666.21\text{ Mm}^3$, diferencia menor al $0.004\%$) por compartir orden $\mathcal{O}(h^4)$. 
 La regla de Boole ($n = 4$), aunque posee mayor orden asintótico $\mathcal{O}(h^6)$, ajusta polinomios de grado $4$ en bloques anchos de $4\text{ días}$ que oscilan levemente ante los quiebres abruptos del hidrograma.

### 4.5 Exceso de Volumen Respecto al Caudal Base y Comparación con el Embalse Colbún

* **Volumen base sin temporal ($Q_{\text{base}} = 268.15\text{ m}^3/\text{s}$ durante $12\text{ días}$):**
  $$V_{\text{base}} = 268.15\text{ m}^3/\text{s} \times (12 \times 86\,400\text{ s}) = 278\,017\,920.0000\text{ m}^3 = \mathbf{278.0179\text{ Mm}^3}$$

* **Exceso de volumen generado por el temporal (usando Simpson $1/3$):**
  $$V_{\text{exceso}} = V_{S1/3} - V_{\text{base}} = 2666.1292 - 278.0179 = \mathbf{2388.1113\text{ Mm}^3}$$

* **Porcentaje respecto a la capacidad del Embalse Colbún ($V_{\text{Colbún}} = 1544.0000\text{ Mm}^3$):**
  $$\text{Porcentaje} = \frac{2388.1113}{1544.0000} \times 100\% = \mathbf{154.6704\%}$$

  El exceso de agua escurrido por el río Maule en solo $12\text{ días}$ superó en más de **$1.54\text{ veces}$** la capacidad máxima total de almacenamiento del Embalse Colbún, lo que explica la necesidad operativa de evacuar caudales extraordinarios por sus vertederos para resguardar la integridad estructural de la presa.

![Hidrograma y Volumen Evacuado del Río Maule](results/p4_hidrograma_volumen.png)

----

## Pregunta 5: Volúmenes Llovidos y Efecto de la Interpolación

**Script asociado:** `src/p5_volumenes.py`

### 5.1 Volumen Total Precipitado en Talca y Equivalente en Piscinas Olímpicas

Con la precipitación acumulada total al cabo de $96\text{ horas}$ de $P(96) = 155.8000\text{ mm} = 0.1558\text{ m}$ sobre una superficie urbana de $A = 232\text{ km}^2 = 2.32 \times 10^8\text{ m}^2$:

1. **Volumen total llovido:**
   $$V_{\text{lluvia}} = P(96) \cdot A = 0.1558\text{ m} \times (232 \times 10^6\text{ m}^2) = \mathbf{36\,145\,600.0000\text{ m}^3} \quad (\mathbf{36.1456\text{ Mm}^3})$$

2. **Equivalente en piscinas olímpicas ($V_{\text{piscina}} = 2500.0000\text{ m}^3$):**
   $$N_{\text{piscinas}} = \frac{36\,145\,600.0000}{2500.0000} = \mathbf{14\,458.2400\text{ piscinas olímpicas}}$$

### 5.2 Precipitación Diaria del 23 y 24 de Junio: Dato Estimado vs. Dato Real

A partir de los acumulados a las $24\text{ h}$ ($P(24) = 54.6000\text{ mm}$) y a las $72\text{ h}$ ($P(72) = 114.8000\text{ mm}$),
 se compara la lluvia caída en cada jornada utilizando $P_{\text{est}}(48) = 82.9100\text{ mm}$ frente a $P_{\text{real}}(48) = 82.4000\text{ mm}$:

| Escenario | Lluvia 23 de Junio $P(48) - P(24)$ $[\text{mm}]$ | Lluvia 24 de Junio $P(72) - P(48)$ $[\text{mm}]$ | Suma 23 + 24 de Junio $[\text{mm}]$ |
| **Con $P(48)$ estimado ($82.9100\text{ mm}$)** | $28.3100$ | $31.8900$ | $60.2000$ |
| **Con $P(48)$ real ($82.4000\text{ mm}$)** | $27.8000$ | $32.4000$ | $60.2000$ |
| **Diferencia (Real $-$ Estimado)** | **$-0.5100$** | **$+0.5100$** | **$0.0000$** |

* **Análisis de conservación del acumulado:** La interpolación sobreestimó la lluvia del 23 de junio en $0.5100\text{ mm}$ ($1.83\%$ relativo) 
y subestimó exactamente en la misma magnitud ($0.5100\text{ mm}$, o $1.57\%$ relativo) la lluvia del 24 de junio. 
No obstante, la **precipitación acumulada conjunta de ambos días permanece invariante en $60.2000\text{ mm}$**, ya que los valores extremos $P(24)$ y $P(72)$ son mediciones observadas exactas y el error de interpolación interna en $t = 48\text{ h}$ se cancela al sumar ambos subperiodos consecutivos.

![Comparación de Lluvia Diaria en Talca](results/p5_lluvia_diaria.png)

## Declaración de Uso de Inteligencia Artificial (Prompts Utilizados)

Como se señalo previamente en el README.md, se aclara lo siguiente:

**Promps usados:**
"1. quiero q me ayudes un poco en un trabajo , primero que todo toma este pdf y analiza la tarea" 

"2. luego podrias Generar el codgio basico de los archivos py con el metodo de cada uno y una funcion para la lectura de csv? por favor"