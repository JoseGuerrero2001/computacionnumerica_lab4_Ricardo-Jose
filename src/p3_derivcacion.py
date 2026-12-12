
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


