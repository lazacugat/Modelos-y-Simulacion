from random import random
from math import comb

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
    data = [6, 7, 3, 4, 7, 3, 7, 2, 6, 3, 7, 8, 2, 1, 3, 5, 8, 7]
    frecuence = [0] * 9
    for i in data:
        frecuence[i] += 1
    n = len(data)
    media = sum(data)/n
    p = media / 8
    prob_data = probability_distribution(8, p)
    T_obs = sum([(frecuence[i] - (n * prob_data[i]))**2 / (n * prob_data[i]) for i in range(9)])
    return p,T_obs

def simulation(N_sim):
    p,T_obs = T()
    p_valor = 0
    prob_data = probability_distribution(8, p)
    for _ in range(N_sim):
        sim = [0]*9
        for _ in range (18):
            pi = binomial_simulation(8,p)
            sim[pi] += 1
        T_sim = sum([(sim[i] - 18 * prob_data[i])**2 / (18 * prob_data[i]) for i in range(9)])
        if T_sim >= T_obs:
            p_valor += 1
    return p_valor / N_sim

def main():
    N_sim = 10000
    p_valor = simulation(N_sim)
    print('p valor: ', p_valor)

main()