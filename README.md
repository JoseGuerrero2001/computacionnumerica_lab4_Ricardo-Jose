#Laboratorio N°4 - Interpolación, Diferenciación e Integración Numérica

**Asignatura:** F-321 Computación Numérica

**Institución:** Universidad Católica del Maule (UCM) - Facultad de Ciencias de la Ingeniería.

**Estudiante:** Ricardo Yañez y José Guerrero.

**Repositorio:** 'computacionnumerica_lab4_Ricardo-Jose'

**Fecha:** 10 - 12 de Diciembre de 2026.

##Descripción del Problema:

Durante el sistema frontal ocurrido entre el **22 y el 25 de Junio de 2023** en la Región del Maule, las estaciones hidrometeorológicas de la Dirección General de Aguas (DGA) 
registraron una precipitación acumulada extraordinaria en Talca y una crecida histórica del río Maule en el sector de Forel.

En este laboratorio se implementan métodos numéricos en Python para reconstruir registros faltantes, modelar la onda de crecida, estimar tasas
de variación instantánea y cuantificar volúmenes hidrológicos:

1. **Interpolación Polinomial de Newton (Diferencia Divididas):** Reconstrucción del registro desaparecido de la precipitación acumulada $P(48) $ en Talca y análisis del error de truncamiento respecto al dato real encontrado.

2. **Sistemas de Vandermonde y Polinomio de Lagrange:** Ajuste de polinomios interpolantes cúbico y cuadrático al hidrograma del río Maule para determinar el instante y caudal peak de la crecida.

3. **Diferenciación Numérica:** Estimación de la intensidad instantánea de lluvia $P'(t)$ y la tasa de variación del caudal $Q'(t)$ mediante diferencias finitas centradas de 3 puntos de orden $\mathcal{0}(h^2)$.

4. **Integración Numérica (Fórmulas de Newton-Cotes):** Cuantificación del volumen total evacuado por el río Maule mediante Trapecio, Simpson $1/3$, Simpson $3/8$ y Newton-Cotes cerrada $n=4$ (Boole), comparando el exceso con la capacidad del Embalse Colbún.

5. **Análisis Volumétrico Hidrometeorológico:** Cálculo del volumen total precipitado sobre la comuna de Talca (en $\text{m}^3$ y piscinas olímpicas) y evaluación del impacto de la interpolación sobre la precipitación diaria.

##Estructura del Repositorio

computacionnumerica_lab4_Ricardo-Jose/
├── README.md
├── informe.md
├── requirements.txt
├── .gitignore
├── data/
│   ├── lluvia_talca.csv
│   └── caudal_maule.csv
├── src/
│   ├── p1_newton.py
│   ├── p2_vandermonde_lagrange.py
│   ├── p3_derivacion.py
│   ├── p4_integracion.py
│   └── p5_volumenes.py
└── results/
    ├── p1_diferencias_divididas.csv
    ├── p1_newton_interpolacion.png
    ├── p2_peaks_crecida.csv
    ├── p2_peak_crecida.png
    ├── p3_intensidad_lluvia.csv
    ├── p3_tasa_caudal.csv
    ├── p3_tasas_variacion.png
    ├── p4_volumenes_newton_cotes.csv
    ├── p4_hidrograma_volumen.png
    ├── p5_volumenes_lluvia.csv
    └── p5_lluvia_diaria.png

Requisitos e Instrucciones de Ejecución

1. Instalación de dependencias
Se requiere Python 3.10 + las bibliotecas indicadas en requirements.txt (numpy y matplotlib):

pip install -r requirements.txt

2. Ejecución de los scripts
Desde la carpeta raiz del repositorio (computacionnumerica_lab4_Ricardo-Jose), ejecutar
cada módulo de forma independiente:

python src/p1_newton.py
python src/p2_vandermonde_lagrange.py
python src/p3_derivacion.py
python src/p4_integracion.py
python src/p5_volumenes.py

Cada script lee automáticamente los datos desde data/, imprime los resultados en la consola
y exporta las tablas .csv y gráficos .png correspondientes dentro de la carpeta results/.

Herramientas de Inteligencia Artificial Utilizadas

Gemini(Google):
Asistencia en la estructuración básica de los códigos en Python. 

**Promps usados:**
"1. quiero q me ayudes un poco en un trabajo , primero que todo toma este pdf y analiza la tarea" 

"2. luego podrias Generar el codgio basico de los archivos py con el metodo de cada uno y una funcion para la lectura de csv? por favor"