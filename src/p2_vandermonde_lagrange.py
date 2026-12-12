from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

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