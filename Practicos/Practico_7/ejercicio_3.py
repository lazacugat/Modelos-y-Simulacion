from random import uniform

def calculate_d(datos):
    m = 0
    n = len(datos)
    datos.sort()
    for j in range(n):
        m_aux = datos[j]
        m = max(m, (j + 1) / n - m_aux, m_aux - j / n)
    return m

def pvalor_simulated(datos,N_sims):
    d_KS = calculate_d(datos)
    pvalor = 0
    n = len(datos)
    for _ in range(N_sims):
        uniformes = [uniform(0, 1) for _ in range(n)]
        d_aux = calculate_d(uniformes)
        if d_aux >= d_KS:
            pvalor += 1
    return pvalor / N_sims

def main():
    datos = [0.12, 0.18, 0.06, 0.33, 0.72, 0.83, 0.36, 0.27, 0.77, 0.74]
    N_sims = 10000
    pvalor = pvalor_simulated(datos, N_sims)
    print(f"Valor estimado del p-valor (simulado): {pvalor:.4f}")

main()