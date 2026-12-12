#Estudiantes: Ricardo Yañez, José Guerrero
#Docente: Juan Manuel
#Carrera: Ingeniería Civil Informática
#Ramo: Computacion numerica

from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

def cargar_caudal(ruta_csv):
    #El código procede a leer el documento cargar_maule.csv, usando el separador (";") y una coma decimal.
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


def trapecio_bloques(y, h):
    total = 0.0
    for i in range(len(y) - 1):
        total += (h / 2.0) * (y[i] + y[i + 1])
    return total

def simpson_13_bloques(y, h):
    total =  0.0
    for i in range(0, len(y) - 1, 2):
        total += (h/3.0)* (y[i] + 4.0 * y[i + 1] + y[i+2])
    return total

def simpson_38_bloques(y, h):
    total = 0.0
    for i in range(0, len(y) - 1,3):
        total += (3.0 * h/ 8.0) * (y[i] + 3.0* y[i+1]+ 3.0 * y[i + 2] + y[i + 3])
    return total

def boole_n4_bloques(y, h):
    total = 0.0
    for i in range(0, len(y) - 1, 4):
        total += (2.0 * h/ 45.0) * (
            7.0 * y[i]+ 32.0 * y[i+2] + 32.0 *y[i+3] + 7.0 * y[i+4])
    return total