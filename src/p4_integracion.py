
#Estudiantes: Ricardo Yañez, José Guerrero
#Docente: Juan Manuel
#Carrera: Ingeniería Civil Informática
#Ramo: Computacion numerica

from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

#Carga de archivos csv

def cargar_caudal(ruta_csv):
    """Lee caudal_maule.csv (separador ';' y coma decimal)."""
    t_lista, q_lista = [], []
    with open(ruta_csv, "r", encoding="latin-1") as f:
        lineas = f.read().splitlines()

    for linea in lineas[1:]:
        if not linea.strip():
            continue
        partes = linea.strip().split(";")
        t_lista.append(float(partes[0].replace(",", ".")))
        q_lista.append(float(partes[1].replace(",", ".")))

    return np.array(t_lista), np.array(q_lista)



#Funcion trapecio

def trapecio_bloques(y, h):
    total = 0.0
    for i in range(len(y) - 1):
        total += (h / 2.0) * (y[i] + y[i + 1])
    return total


#Funcion simpson 1/3

def simpson_13_bloques(y, h):
    total = 0.0
    for i in range(0, len(y) - 1, 2):
        total += (h / 3.0) * (y[i] + 4.0 * y[i + 1] + y[i + 2])
    return total


#Funcion simpson 3/8

def simpson_38_bloques(y, h):
    total = 0.0
    for i in range(0, len(y) - 1, 3):
        total += (3.0 * h / 8.0) * (y[i] + 3.0 * y[i + 1] + 3.0 * y[i + 2] + y[i + 3])
    return total


#Funcion boleana

def boole_n4_bloques(y, h):
    total = 0.0
    for i in range(0, len(y) - 1, 4):
        total += (2.0 * h / 45.0) * (
            7.0 * y[i] + 32.0 * y[i + 1] + 12.0 * y[i + 2] + 32.0 * y[i + 3] + 7.0 * y[i + 4]
        )
    return total

def main():
    raiz = Path(__file__).resolve().parent.parent
    ruta_csv = raiz / "data" / "caudal_maule.csv"
    carpeta_res = raiz / "results"
    carpeta_res.mkdir(exist_ok=True)

    t_all, q_all = cargar_caudal(ruta_csv)
    idx = [np.where(t_all == d)[0][0] for d in range(13)]
    t_tramo = t_all[idx]
    q_tramo = q_all[idx]
    h_seg = 86400.0

    v_trap = trapecio_bloques(q_tramo, h_seg) / 1e6
    v_s13 = simpson_13_bloques(q_tramo, h_seg) / 1e6
    v_s38 = simpson_38_bloques(q_tramo, h_seg) / 1e6
    v_nc4 = boole_n4_bloques(q_tramo, h_seg) / 1e6

    v_base = (268.15 * 12.0 * h_seg) / 1e6
    exceso = v_s13 - v_base
    pct_colbun = (exceso / 1544.0) * 100.0

    print("=== P4: Integración Newton-Cotes (t = 0 a 12 días) ===")
    print(f"Trapecio: {v_trap:.4f} Mm^3 | Simpson 1/3: {v_s13:.4f} Mm^3")
    print(f"Simpson 3/8: {v_s38:.4f} Mm^3 | Boole n=4: {v_nc4:.4f} Mm^3")
    print(f"Exceso vs Colbún: {exceso:.4f} Mm^3 ({pct_colbun:.4f} %)")

    # Exportar tabla CSV a results/
    ruta_tabla = carpeta_res / "p4_volumenes_newton_cotes.csv"
    with open(ruta_tabla, "w", encoding="utf-8") as f:
        f.write("metodo;bloques;volumen_Mm3\n")
        f.write(f"Trapecio;12 tramos;{v_trap:.4f}\n")
        f.write(f"Simpson 1/3;6 bloques;{v_s13:.4f}\n")
        f.write(f"Simpson 3/8;4 bloques;{v_s38:.4f}\n")
        f.write(f"Newton-Cotes n=4 (Boole);3 bloques;{v_nc4:.4f}\n")
        f.write(f"Volumen base (sin temporal);12 dias;{v_base:.4f}\n")
        f.write(f"Exceso (Simpson 1/3 - base);12 dias;{exceso:.4f}\n")

    # Generar gráfico en results/
    plt.figure(figsize=(8, 5))
    plt.plot(t_tramo, q_tramo, "-o", color="tab:blue", label="Caudal diario Q(t)")
    plt.fill_between(t_tramo, 268.15, q_tramo, color="tab:cyan", alpha=0.35, label=f"Exceso crecida ({exceso:.2f} Mm³)")
    plt.axhline(268.15, color="tab:gray", linestyle="--", label="Caudal base sin temporal (268.15 m³/s)")
    plt.title("Volumen Evacuado por el Río Maule (22 junio - 4 julio 2023)")
    plt.xlabel("Tiempo t [días desde 22 junio]")
    plt.ylabel("Caudal Q(t) [m³/s]")
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.legend()
    plt.tight_layout()
    plt.savefig(carpeta_res / "p4_hidrograma_volumen.png", dpi=150)
    plt.close()


if __name__ == "__main__":
    main()