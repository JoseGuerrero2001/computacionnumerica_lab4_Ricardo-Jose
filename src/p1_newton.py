

#Estudiantes: Ricardo Yañez, José Guerrero
#Docente: Juan Manuel
#Carrera: Ingeniería Civil Informática
#Ramo: Computacion numerica

import numpy as np
from pathlib import Path
import matplotlib.pyplot as plt

# Leer el archivo lluvia_talca.csv (separado por ; y trabajando con "," para los decimales)

def cargar_lluvia(ruta_csv):

    t_lista = []
    p_lista = []

    with open(ruta_csv , "r" , encoding="latin-1") as f:

        lineas = f.read().splitlines()

    for linea in lineas[1 : ]:
        if not linea.strip():
            continue
        partes = partes = linea.strip().split(";")
        t_val = float(partes[0].replace(",", "."))
        p_str = partes[1].strip()
        p_val = np.nan if p_str.lower() == "sin dato" else float(p_str.replace(",", "."))
        t_lista.append(t_val)
        p_lista.append(p_val)
    return np.array(t_lista), np.array(p_lista)


# Construccion de la tabla de diferencias divididas de Newton

def diferencias_divididas(x , y):

    n = len( x )
    tabla = np.zeros((n , n))
    tabla[ : , 0 ] = y

    for j in range(1 , n):

        for i in range (n - j):

            tabla[i , j] = (tabla[i + 1 , j - 1] - tabla[i , j - 1]) / (x[i + j] - x[i])
    return tabla


# Evaluacion de el polinomio de Newton progresivo en t_eval

def newton_progresivo(x , tabla ,t_eval):

    resultado = tabla [0 ,0]
    producto = 1.0

    for k in range(1 , len(x)):
        producto *= (t_eval - x[k -1])
        resultado += tabla[0 , k] * producto
    return resultado


# Evaluacion de el polinomio de Newton regresivo en t_eval

def newton_regresivo(x , tabla , t_eval):
    n = len(x)
    resultado = tabla[n - 1 , 0]
    producto  = 1.0

    for k in range(1 , n):
        producto *= (t_eval - x[n - k])
        resultado += tabla[n - 1 - k , k ] * producto
    return resultado


# Archivo Main

def main():
    raiz = Path(__file__).resolve().parent.parent
    ruta_csv = raiz / "data" / "lluvia_talca.csv"
    carpeta_res = raiz / "results"
    carpeta_res.mkdir(exist_ok=True)

    t_all, p_all = cargar_lluvia(ruta_csv)

# P1.1: Tabla de diferencias divididas con S = {39, 42, 45, 51, 54}
    nodos_5 = [39.0, 42.0, 45.0, 51.0, 54.0]
    idx_5 = [np.where(t_all == val)[0][0] for val in nodos_5]
    x5 = t_all[idx_5]
    y5 = p_all[idx_5]
    tabla_5 = diferencias_divididas(x5, y5)


# P1.2: Estimación P(48)
    t_obj = 48.0
    p48_prog = newton_progresivo(x5, tabla_5, t_obj)
    p48_reg = newton_regresivo(x5, tabla_5, t_obj)


# P1.3: Error estimado agregando t = 57
    nodos_6 = [39.0, 42.0, 45.0, 51.0, 54.0, 57.0]
    idx_6 = [np.where(t_all == val)[0][0] for val in nodos_6]
    x6 = t_all[idx_6]
    y6 = p_all[idx_6]
    tabla_6 = diferencias_divididas(x6, y6)
    f_0_5 = tabla_6[0, 5]
    prod_error = np.prod(t_obj - x5)
    error_estimado = f_0_5 * prod_error


# P1.4: Comparación con dato real P(48) = 82.4 mm
    p48_real = 82.4
    error_real = p48_real - p48_prog
    error_abs = abs(error_real)
    error_rel = (error_abs / p48_real) * 100.0


    print("=== P1: Interpolacion de Newton ===")
    print(f"P(48) progresivo: {p48_prog:.4f} mm | regresivo: {p48_reg:.4f} mm")
    print(f"Error estimado R4(48): {error_estimado:.4f} mm")
    print(f"Error abs: {error_abs:.4f} mm | Error rel: {error_rel:.4f} %")

# Exportar tabla CSV a results/
    ruta_tabla = carpeta_res / "p1_diferencias_divididas.csv"
    with open(ruta_tabla, "w", encoding="utf-8") as f:
        f.write("t_h;P_mm;orden_1;orden_2;orden_3;orden_4\n")
        for i in range(len(x5)):
            vals = [f"{tabla_5[i, j]:.6f}" if j < len(x5) - i else "" for j in range(5)]
            f.write(f"{x5[i]:.1f};" + ";".join(vals) + "\n")

# Generar gráfico en results/
    t_fino = np.linspace(39.0, 54.0, 200)
    p_interp = [newton_regresivo(x5, tabla_5, ti) for ti in t_fino]

    plt.figure(figsize=(8, 5))
    plt.plot(t_fino, p_interp, label="Polinomio de Newton (grado 4)", color="tab:blue")
    plt.scatter(x5, y5, color="black", zorder=5, label="Nodos usados S")
    plt.scatter([t_obj], [p48_prog], color="tab:red", marker="D", s=70, zorder=6, label=f"Estimado P(48) = {p48_prog:.4f} mm")
    plt.scatter([t_obj], [p48_real], color="tab:green", marker="o", s=70, zorder=6, label=f"Real P(48) = {p48_real:.4f} mm")
    plt.title("Interpolación de Newton en Talca (t = 48 h)")
    plt.xlabel("Tiempo t [h]")
    plt.ylabel("Lluvia acumulada P(t) [mm]")
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.legend()
    plt.tight_layout()
    plt.savefig(carpeta_res / "p1_newton_interpolacion.png", dpi=150)
    plt.close()


if __name__ == "__main__":
    main()