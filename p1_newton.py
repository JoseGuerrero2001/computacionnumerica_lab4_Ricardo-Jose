#Estudiantes: Ricardo Yañez, José Guerrero
#Docente: Juan Manuel
#Carrera: Ingeniería Civil Informática


#p1_newton.py de referencia

#Interpolación de Newton en nodos no equiespaciados para estimar P(48) en Talca.

def tabla_diferencias_divididas(x, y):
    """ Construye una tabla de diferencias divididas.
    Devuelve una lista de filas (una por nodo) con sus diferencias.
    """
    n = len(x)

    #Construimos una matriz de n x n llena de ceros
    tabla = [[0.0 for _ in range(n)] for _ in range(n)]
    
    # Primera columna es y_i
    for i in range(n):
        tabla[i][0] = float(y[i])
    
    # Columnas j = 1 hasta n-1
    for j in range(1, n):
        for i in range(n - j):
            numerador = tabla[i + 1][j - 1] - tabla[i][j - 1]
            denominador = x[i + j] - x[i]
            tabla[i][j] = numerador / denominador
    
    return tabla

def evaluar_newton_progresivo(x, tabla, t_eval):
    """Evalúa el polinomio de Newton progresivo desde x[0] en t_Eval
    N(t) = f[x0] + f[x0,x1](t-x0) + f[x0,x1,x2](t-x0)(t-x1) + ... + f[x0,...,xn](t-x0)...(t-xn-1)
    """

    n = len(x)
    resultado = tabla[0][0]
    producto = 1.0

    for k in range(1, n):
        producto = producto * (t_eval * x[k - 1])
        resultado = resultado + tabla[0][k] * producto

    return resultado

def main():
    # Nodos bajo efecto S = {39, 42, 45, 51, 54} y sus lluvias acum. [mm] desde tabla 1.
    x_5 = [39.0, 42.0, 45.0, 51.0, 54.0]
    y_5 = [74.4, 77.1, 78.4, 90.6, 96.8]

    tabla_4 = tabla_diferencias_divididas(x_5, y_5)

    print("P1.1: Tabla de diferencias divididas (5 nodos, hasta orden 4)")
    for i in range(len(x_5)):
        fila_str = f"t={x_5[i]:4.1f} h | y={y_5[i]:6.4f}"
        for j in range(1, len(x_5)- i):
            fila_str += f" | orden{j}: {tabla_4[i][j]:10.6f}"
        print(fila_str)

    t_objetivo = 48.0
    p_48_est = evaluar_newton_progresivo(x_5, tabla_4, t_objetivo)
    print(f"\n P1.2: Estimacion en t = {t_objetivo:.0f} ")
    print(f"P_est(48) = {p_48_est:.4f} mm")

    # p1.3: Agregamos el nodo t = 57 (P(57) = 102.2 mm) para estimar el error
    x_6 = [39.0, 42.0, 45.0, 51.0, 54.0, 57.0]
    y_6 = [74.4, 77.1, 78.4, 90.6, 96.8, 102.2]
    tabla_5 = tabla_diferencias_divididas(x_6, y_6)

    prod_5 = 1.0
    for k in range(5):
        prod_5 = prod_5 * (t_objetivo - x_6[k])
    error_estimado = tabla_5[0][5] * prod_5

    print("\n P1.3: Error estimado con nodo adicional t = 57")
    print(f"f[39, 42, 45, 51, 54, 57] = {tabla_5[0][5]:.8f}")
    print(f"Error estimado = {error_estimado:.4f} mm")

    p_48_real = 82.4
    error_absoluto = abs(p_48_real - p_48_est)
    error_relativo_pct = (error_absoluto / p_48_real) * 100.0

    # Error confirmado: real - estimado (o estimado - real)
    diferencia_real_menos_est = p_48_real - p_48_est

    print("\n P1.4: Comparación con valor real P(48) = 82.4 mm")
    print(f"P_real(48) = {p_48_real:.4f} mm")
    print(f"Error absoluto = {error_absoluto:.4f} mm")
    print(f"Error relativo = {error_relativo_pct:.4f} %")
    print(f"P_real - P_est = {diferencia_real_menos_est:.4f} mm")

    if __name == "__main__":
        main()
