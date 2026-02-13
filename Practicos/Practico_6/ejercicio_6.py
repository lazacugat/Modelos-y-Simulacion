from random import random, uniform
from math import sqrt
from scipy import stats

def simulate_pi():
    x = uniform(-1, 1)
    y = uniform(-1, 1)
    if x**2 + y**2 <= 1:
        return 1
    return 0

def estimador_p(d):
    X = simulate_pi()
    n = 1
    p = X / n
    while n <= 100 or sqrt(p * (1-p) / n) > d:
        n += 1
        X = simulate_pi()
        p += (X - p) / n
    return n, p

def estimador_p_c(z_alfa_2, L):
    d = L / (2 * z_alfa_2)
    X = simulate_pi()
    n = 1
    p = X / n
    while n <= 100 or sqrt(p * (1-p) / n) > d:
        n += 1
        X = simulate_pi()
        p += (X - p) / n
    S = sqrt(p * (1-p) / n)
    Intervalo = (p - z_alfa_2 * S, p + z_alfa_2 * S)
    return n, Intervalo


def main():
    alpha = 1 - 0.95
    z_alfa_2 = stats.norm.ppf(1-alpha/2)
    L = 0.1
    n,p = estimador_p(0.01)
    print(f"Estimación de pi: {4 * p:.4f}, Número de muestras: {n}")
    n, I = estimador_p_c(z_alfa_2, L)
    print(f"Intervalo de Estimación de pi: {4 * I[0]:.4f}, {4 * I[1]:.4f}, Número de muestras: {n}")

main()

