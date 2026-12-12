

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

def diferencias_divivididas(x , y):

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
    tabla_5 = diferencias_divivididas(x5, y5)


# P1.2: Estimación P(48)
    t_obj = 48.0
    p48_prog = newton_progresivo(x5, tabla_5, t_obj)
    p48_reg = newton_regresivo(x5, tabla_5, t_obj)
