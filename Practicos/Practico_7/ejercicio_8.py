import random
import math

def f(x):
    return math.erf(x/math.sqrt(2.))/2.+0.5

def calculate_d_nor(datos):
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
    d_KS = calculate_d_nor(datos)
    pvalor = 0
    n = len(datos)
    for _ in range(N_sims):
        uniformes = [random.uniform(0, 1) for _ in range(n)]
        d_aux = calculate_d(uniformes)
        if d_aux >= d_KS:
            pvalor += 1
    return pvalor / N_sims

def rt(df): # df grados de libertad 
    x = random.gauss(0.0, 1.0) 
    y = 2.0*random.gammavariate(0.5*df, 2.0) 
    return x / (math.sqrt(y/df))

def main():
    tam = [10,20,100,1000]
    for size in tam:
        student = [rt(11) for _ in range(size)]
        print(f"Muestra de tamaño {size}")
        N_sims = 10000
        pvalor = pvalor_simulated(student, N_sims)
        print(f"Valor estimado del p-valor (simulado): {pvalor:.4f}")

main()