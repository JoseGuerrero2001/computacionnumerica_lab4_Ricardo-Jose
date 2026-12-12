#Estudiantes: Ricardo Yañez, José Guerrero
#Docente: Juan Manuel
#Carrera: Ingeniería Civil Informática
#Ramo: Computacion numerica

from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt


def cargar_caudal(ruta_csv):
    #Lee caudal_maule.csv (el separador ';' y coma con decimal).
    t_lista, q_lista = [], []
    with open(ruta_csv, 'r', encoding="latin-1") as f:
        lineas = f.read().splitlines()
    
    for linea in lineas[1:]:
        if not linea.strip():
            continue
        partes = linea.strip().split(";")
        t_lista.append(float(partes[0].replace(",", ".")))
        q_lista.append(float(partes[1].replace(",", ".")))

    return np.array(t_lista), np.array(q_lista)



def resolver_gauss(A, b):
    #Resuelve Ax = b mediante eliminación gaussiana por pivoteo parcial.
    n = len(b)
    M = np.hstack([A.astype(float), b.reshape(-1, 1).astype(float)])

    for i in range(n):
        fila_max = i + np.argmax(np.abs(M[i:, i]))
        M[[i, fila_max]] = M[[fila_max, i]]
        for j in range(i + 1, n):
            factor = M [j, i] / M[i, i]
            M[j, i:] -= factor * M[i, i:]

    x = np.zeros(n)
    for i in range(n - 1, -1, -1):
        x[i] = (M[i, -1] - np.dot(M[i, i + 1:n], x[i + 1:n])) / M[i, i]
    return x

def evaluar_polinomio(t, coefs):
    #Evalúa a_n*t^n + ... + a_1*t + a_0
    grado = len(coefs) - 1
    return sum(coefs[i] * (t ** (grado - i)) for i in range(len(coefs)))

def lagrange(x_nodos, y_nodos, t_eval):
    #Evalúa el polinomio interpolante en forma de Lagrange.
    total = 0.0
    n = len(x_nodos)
    for i in range(n):
        li = 1.0
        for j in range(n):
            if i != j:
                li *= (t_eval - x_nodos[j]) / (x_nodos[i] - x_nodos[j])
        total += y_nodos[i] * li
    return total

def dias_a_fecha_hora(t_dias):
    #Convierte al valor t (días desde el 22 de junio 00:00) a fecha y horas.
    dia_entero = int(np.floor(t_dias))
    horas_dec = (t_dias - dia_entero) * 24.0
    hora = int(np.floor(horas_dec))
    minuto = int(round((horas_dec - hora) * 60.0))
    return f"{22 + dia_entero} de junio, {hora:02d}:{minuto:02d} h"

def main():
    raiz = Path(__file__).resolve().parent.parent
    ruta_csv = raiz / "data" / "caudal_maule.csv"
    carpeta_res = raiz / "results"
    carpeta_res.mkdir(exist_ok=True)

    t_all, q_all = cargar_caudal(ruta_csv)     #Funcion en proceso.

    # P2.1: Vandermonde 4x4 en S = {0, 1, 2, 3}
    s4 = [0.0, 1.0, 2.0, 3.0]
    idx4 = [np.where(t_all == val) [0][0] for val in s4]
    t4 = t_all[idx4]
    q4 = q_all[idx4]

    A4 = np.column_stack([t4**3, t4**2, t4, np.ones_like(t4)])
    coefs3 = resolver_gauss(A4, q4)

    # P2.2: Verificación en valor t = 2.5
    val_vand = evaluar_polinomio(2.5, coefs3)
    val_lagr = lagrange(t4, q4, 2.5)

    #P2.3: Momento Peak cúbico P3'(t) = 0
    a3, a2, a1, _ = coefs3
    A_cuad, B_cuad, C_cuad = 3.0 * a3, 2.0 * a2, a1
    disc = B_cuad**2 - 4.0 * A_cuad * C_cuad
    r1 = (-B_cuad + np.sqrt(disc)) / (2.0 * A_cuad) 
    r2 = (-B_cuad - np.sqrt(disc)) / (2.0 * A_cuad)
    t_peak3 = r1 if 0.0 <= r1 <= 3.0 else r2
    q_peak3 = evaluar_polinomio(t_peak3, coefs3)
    fecha_peak3 = dias_a_fecha_hora(t_peak3)

    # P2.4: Peak cuadrático en S = {1, 2, 3}
    s3 = [1.0, 2.0, 3.0]
    idx3 = [np.where(t_all == val) [0][0] for val in s3]
    t3 = t_all[idx3]
    q3 = q_all[idx3]
    A3 = np.column_stack([t3**2, t3, np.ones_like(t3)])
    coefs2 = resolver_gauss(A3, q3)
    t_peak2 = -coefs2[1] / (2.0 * coefs2[0])
    q_peak2 = evaluar_polinomio(t_peak2, coefs2)
    fecha_peak2 = dias_a_fecha_hora(t_peak2)

    print("- - - P2: Vandermonde y Lagrange - - -")
    print(f"P3(2.5) Vandermonde: {val_vand:.4f}| Lagrange: {val_lagr:.4f} m^3/s")
    print(f"Peak P3: t* = {t_peak3:.4f} d ({fecha_peak3}) -> {q_peak3:.4f} m^3/s")
    print(f"Peak P2: t* = {t_peak2:.4f} d ({fecha_peak2}) -> {q_peak2:.4f} m^3/s")

    #Exportar tabla CSV a results/
    ruta_tabla = carpeta_res / "p2_peaks_crecida.csv"
    with open(ruta_tabla, "w", encoding="utf-8") as f:
        f.write("modelo;t_peak_dias;fecha_hora_aprox;Q_max_m3s;tipo_calculo\n")
        f.write(f"Cubico P3 (S={{0,1,2,3}}); {t_peak3:.4f};{fecha_peak3};{q_peak3:.4f};Interpolacion\n")
        f.write(f"Cuadratico P2 (S={{1,2,3}});{t_peak2:.4f};{fecha_peak2};{q_peak2:.4f};Interpolacion\n")

    #Generar gráfico en results/

    t_fino3 = np.linspace(0.0, 3.0, 200)
    t_fino2 = np.linspace(1.0, 3.0, 150)
    q_fino3 = [evaluar_polinomio(ti, coefs3) for ti in t_fino3]
    q_fino2 = [evaluar_polinomio(ti, coefs2) for ti in t_fino2]

    plt.figure(figsize=(8, 5))
    plt.plot(t_fino3, q_fino3, label = "Polinomio Cúbico P3(t)", color="tab:blue")
    plt.plot(t_fino2, q_fino2, "--", label="Polinomio Cuadrático P2(t)", color= "tab:orange")
    plt.scatter(t4, q4, color= "black", zorder=5, label= "Datos diarios Q(t)")
    plt.scatter([t_peak3], [q_peak3], color="tab:red", s= 70, zorder=6, label= f"Peak P3: {q_peak3:.1f}m^3/s (t={t_peak3:.2f} d)")
    plt.scatter([t_peak2], [q_peak2], color="tab:green", marker="^", s=70, zorder=6, label=f"Peak P2: {q_peak2:.1f} m^3/s (t={t_peak2:.2f}d)")
    plt.title("Estimación del Peak de Crecida del Río Maule")
    plt.xlabel("Tiempo t [días desde 22 junio]")
    plt.ylabel("Caudal Q(t) [m^3/s]")
    plt.grid(True, linestyle = "--", alpha = 0.5)
    plt.legend()
    plt.tight_layout()
    plt.savefig(carpeta_res / "p2_peak_crecida.png", dpi= 150)
    plt.close()


if __name__ == "__main__":
    main()