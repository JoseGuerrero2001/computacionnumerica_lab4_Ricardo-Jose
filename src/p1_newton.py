

#Estudiantes: Ricardo Yañez, José Guerrero
#Docente: Juan Manuel
#Carrera: Ingeniería Civil Informática

import numpy as np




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






