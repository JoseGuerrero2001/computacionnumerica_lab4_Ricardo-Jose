
#Estudiantes: Ricardo Yañez, José Guerrero
#Docente: Juan Manuel
#Carrera: Ingeniería Civil Informática
#Ramo: Computacion numerica

from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt


def derivada_central(y_mas, y_menos, h):
    """Fórmula de diferenciación numérica central de 3 puntos O(h^2)."""
    return (y_mas - y_menos) / (2.0 * h)


