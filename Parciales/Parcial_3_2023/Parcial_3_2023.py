from random import random,uniform
from math import comb,sqrt
from scipy import stats

frecuence = [10,44,67,52, 27]
cantidad_total = sum(frecuence) 
cantidad_ni = len(frecuence)
p_estimado = sum([i * frecuence[i] for i in range(cantidad_ni)]) / (cantidad_total * 4)  # cambiar aca 
print('p estimado: ', p_estimado)

def binomial_simulation(n,p) :
    successes = 0
    for _ in range(n):
        U = random()
        if U <= p:
            successes += 1
    return successes

def probability_distribution(n, p):
    prob = [0] * (n + 1)
    for k in range(n + 1):
        prob[k] = comb(n, k) * (p ** k) * ((1 - p) ** (n - k))
    return prob

def T():
    prob_data = probability_distribution(4, p_estimado) #cambiar aca
    print('Probabilidad de la distribucion: ', prob_data)
    probabilidades = [(frecuence[i] - cantidad_total * prob_data[i])**2 / (cantidad_total * prob_data[i]) for i in range(cantidad_ni)]
    print('Probabilidades: ', probabilidades)
    T_obs = sum([(frecuence[i] - cantidad_total * prob_data[i])**2 / (cantidad_total * prob_data[i]) for i in range(cantidad_ni)])
    print('T observado: ', T_obs)
    return T_obs

def simulation(N_sim):
    T_obs = T()
    p_valor = 0
    for _ in range(N_sim):
        sim = [0]*cantidad_ni
        for _ in range (cantidad_total):
            pi = binomial_simulation(4,p_estimado) # cambiar aca
            sim[pi] += 1
        p_sim = 0
        for i in range(cantidad_ni):
            p_sim += i * sim[i]
        p_sim /= (cantidad_total * 4) # cambiar aca
        prob_data1 = probability_distribution(4, p_sim) # cambiar aca
        T_sim = sum([(sim[i] - cantidad_total * prob_data1[i])**2 / (cantidad_total * prob_data1[i]) for i in range(cantidad_ni)])
        if T_sim >= T_obs:
            p_valor += 1
    return p_valor / N_sim

#--------------------------------------

def simulate_corazao():
    x = uniform(-1.5, 1.5)
    y = uniform(-1.5, 1.5)
    if (x**2 + y**2 - 1)**3 <= x**2 * y**3:
        return 1
    return 0

def estimador_p():
    X = simulate_corazao()
    n = 1
    p = X / n
    while n <= 100:
        n += 1
        X = simulate_corazao()
        p += (X - p) / n
    return n, p

def estimador_p_c(z_alfa_2, L):
    d = L / (2 * z_alfa_2)
    X = simulate_corazao()
    n = 1
    p = X / n
    while n <= 100 or sqrt(p * (1-p) / n) > d:
        n += 1
        X = simulate_corazao()
        p += (X - p) / n
    S = sqrt(p * (1-p) / n)
    Intervalo = (p - z_alfa_2 * S, p + z_alfa_2 * S)
    return n, Intervalo


def main():
    N_sim = 10000
    p_valor = simulation(N_sim)
    print('p valor: ', p_valor)
    if p_valor < 0.04:
        print("Se rechaza la hipótesis nula")
    alpha = 1 - 0.95
    z_alfa_2 = stats.norm.ppf(1-alpha/2)
    L = 0.1
    n,p = estimador_p()
    print(f"Estimación de corazao: {9 * p:.4f}, Número de muestras: {n}")
    n, I = estimador_p_c(z_alfa_2, L)
    print(f"Intervalo de Estimación de corazao: {9 * I[0]:.4f}, {9 * I[1]:.4f}, Número de muestras: {n}")

main()

