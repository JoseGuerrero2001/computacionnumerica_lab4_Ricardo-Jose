#Estudiantes: Ricardo Yañez, José Guerrero
#Docente: Juan Manuel
#Carrera: Ingeniería Civil Informática
#Ramo: Computacion numerica

from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

#Lee lluvia_talca.csv (separador ';' y coma decimal).
def cargar_lluvia(ruta_csv):
    t_lista, p_lista = [], []
    with open(ruta_csv, "r", encoding="latin-1") as f:
        lineas = f.read().splitlines()

    for linea in lineas[1:]:
        if not linea.strip():
            continue
        partes = linea.strip().split(";")
        t_lista.append(float(partes[0].replace(",", ".")))
        p_str = partes[1].strip()
        p_lista.append(np.nan if p_str.lower() == "sin dato" else float(p_str.replace(",", ".")))

    return np.array(t_lista), np.array(p_lista)

def main():
    raiz = Path(__file__).resolve().parent.parent
    ruta_csv = raiz / "data" / "lluvia_talca.csv"
    carpeta_res = raiz / "results"
    carpeta_res.mkdir(exist_ok=True)

    t_all, p_all = cargar_lluvia(ruta_csv)

    # P5.1: Volumen total en Talca y piscinas olímpicas
    p96 = p_all[np.where(t_all == 96.0)[0][0]]
    vol_total_m3 = p96 * 0.001 * (232.0 * 1e6)
    piscinas = vol_total_m3 / 2500.0

    # P5.2: Lluvia diaria 23 y 24 de junio
    p24 = p_all[np.where(t_all == 24.0)[0][0]]
    p72 = p_all[np.where(t_all == 72.0)[0][0]]
    p48_est = 82.9100
    p48_real = 82.4000