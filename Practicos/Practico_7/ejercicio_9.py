from math import exp
import random

def f(x,lamda_estimado):
    return 1 - exp(-x/lamda_estimado)

def calculate_d_exp(datos):
    m = 0
    n = len(datos)
    lambda_estimado = sum(datos) / len(datos)
    datos.sort()
    for j in range(n):
        datos[j] = f(datos[j], lambda_estimado)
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
    d_KS = calculate_d_exp(datos)
    pvalor = 0
    n = len(datos)
    for _ in range(N_sims):
        uniformes = [random.uniform(0, 1) for _ in range(n)]
        d_aux = calculate_d(uniformes)
        if d_aux >= d_KS:
            pvalor += 1
    return pvalor / N_sims

def main():
    muestra = [1.6, 10.3, 3.5, 13.5, 18.4, 7.7, 24.3, 10.7, 8.4, 4.9, 7.9, 12, 16.2, 6.8, 14.7]
    N_sims = 10000
    pvalor = pvalor_simulated(muestra, N_sims)
    print(f"Valor estimado del p-valor (simulado): {pvalor:.4f}")

main()

