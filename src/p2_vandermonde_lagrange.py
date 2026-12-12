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
