from math import exp,erf, sqrt
import random
from scipy.stats import norm

def f(x, mu_estimado, sigma_estimado):
    return norm.cdf(x, mu_estimado, sigma_estimado)

def calculate_d_nor(datos):
    m = 0
    n = len(datos)
    datos.sort()
    media_muestral = sum(datos)/len(datos)
    var_m = 0
    for i in datos:
        var_m += (i - media_muestral)**2
    desvio_m = sqrt(var_m/(len(datos)-1))
    mu_estimado = media_muestral
    sigma_estimado = desvio_m
    for j in range(n):
        datos[j] = f(datos[j], mu_estimado, sigma_estimado)
    for j in range(n):
        m_aux = datos[j]
        m = max(m, (j + 1) / n - m_aux, m_aux - j / n)
    return m

def calculate_d(datos):
    m = 0
    n = len(datos)
    datos.sort()
    for j in range(n):
        m_aux = datos[j]
        m = max(m, (j + 1) / n - m_aux, m_aux - j / n)
    return m

def pvalor_simulated(datos,N_sims):
    d_KS = calculate_d_nor(datos)
    pvalor = 0
    n = len(datos)
    for _ in range(N_sims):
        uniformes = [random.uniform(0, 1) for _ in range(n)]
        d_aux = calculate_d(uniformes)
        if d_aux >= d_KS:
            pvalor += 1
    return pvalor / N_sims

def main():
    muestra = [91.9, 97.8, 111.4, 122.3, 105.4, 95.0, 103.8, 99.6, 96.6, 119.3, 104.8, 101.7]
    N_sims = 10000
    pvalor = pvalor_simulated(muestra, N_sims)
    print(f"Valor estimado del p-valor (simulado): {pvalor:.4f}")

main()

