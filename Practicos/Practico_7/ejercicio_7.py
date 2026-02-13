from random import uniform, random
from math import exp, log

def f(x):
    return 1 - exp(-x)

def calculate_d_exp(datos):
    m = 0
    n = len(datos)
    datos.sort()
    for j in range(n):
        datos[j] = f(datos[j])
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
        uniformes = [uniform(0, 1) for _ in range(n)]
        d_aux = calculate_d(uniformes)
        if d_aux >= d_KS:
            pvalor += 1
    return pvalor / N_sims

def exponencial(lamda):
    U = 1 - random()
    return -log(U) / lamda

def main():
    exponenciales = [exponencial(1) for _ in range(30)]
    N_sims = 10000
    pvalor = pvalor_simulated(exponenciales, N_sims)
    print(f"Valor estimado del p-valor (simulado): {pvalor:.4f}")

main()