
#Estudiantes: Ricardo Yañez, José Guerrero
#Docente: Juan Manuel
#Carrera: Ingeniería Civil Informática
#Ramo: Computacion numerica

from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt


def cargar_csv(ruta_csv):
    """Lee un CSV de dos columnas con separador ';' y coma decimal."""
    col1, col2 = [], []
    with open(ruta_csv, "r", encoding="latin-1") as f:
        lineas = f.read().splitlines()

    for linea in lineas[1:]:
        if not linea.strip():
            continue
        partes = linea.strip().split(";")
        col1.append(float(partes[0].replace(",", ".")))
        val2 = partes[1].strip()
        col2.append(np.nan if val2.lower() == "sin dato" else float(val2.replace(",", ".")))

    return np.array(col1), np.array(col2)

def derivada_central(y_mas, y_menos, h):
    """Fórmula de diferenciación numérica central de 3 puntos O(h^2)."""
    return (y_mas - y_menos) / (2.0 * h)


def main():
    raiz = Path(__file__).resolve().parent.parent
    carpeta_data = raiz / "data"
    carpeta_res = raiz / "results"
    carpeta_res.mkdir(exist_ok=True)

    t_lluvia, p_lluvia = cargar_csv(carpeta_data / "lluvia_talca.csv")
    t_caudal, q_caudal = cargar_csv(carpeta_data / "caudal_maule.csv")

    # P3.1: P'(t) con h = 3 h
    t_eval_lluvia = [6.0, 18.0, 30.0, 54.0, 78.0]
    h_lluvia = 3.0
    dp_vals = []
    for ti in t_eval_lluvia:
        p_mas = p_lluvia[np.where(t_lluvia == ti + h_lluvia)[0][0]]
        p_menos = p_lluvia[np.where(t_lluvia == ti - h_lluvia)[0][0]]
        dp_vals.append(derivada_central(p_mas, p_menos, h_lluvia))

    i_max = max(dp_vals)
    t_max = t_eval_lluvia[dp_vals.index(i_max)]

    # P3.2 y P3.3
    dp_78_h1 = derivada_central(148.7, 141.5, 1.0)
    caudal_lluvia_m3h = i_max * 0.001 * (232.0 * 1e6)

    # P3.4: Q'(t) para t = 1..7 días (h = 1 día)
    t_eval_caudal = list(range(1, 8))
    dq_vals = []
    for ti in t_eval_caudal:
        q_mas = q_caudal[np.where(t_caudal == ti + 1.0)[0][0]]
        q_menos = q_caudal[np.where(t_caudal == ti - 1.0)[0][0]]
        dq_vals.append(derivada_central(q_mas, q_menos, 1.0))

    print("=== P3: Diferenciación Numérica ===")
    print(f"Máxima intensidad P'({t_max:.0f}) = {i_max:.4f} mm/h -> {caudal_lluvia_m3h:.4f} m^3/h")
    print(f"P'(78) con h=1 h: {dp_78_h1:.4f} mm/h (vs {dp_vals[-1]:.4f} mm/h con h=3 h)")