
#Estudiantes: Ricardo Yañez, José Guerrero
#Docente: Juan Manuel
#Carrera: Ingeniería Civil Informática
#Ramo: Computacion numerica

from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt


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