from scipy.stats import chi2
from random import random

esp = [0.31, 0.22, 0.12, 0.10, 0.08, 0.06, 0.04, 0.04, 0.02, 0.01]

def T_obs():
    obs = [188,138,87,65,48,32,30,34,13,2]
    n = sum(obs)
    T_obs = 0
    for i in range(len(obs)):
        T_obs += (obs[i] - n * esp[i]) ** 2 / (n * esp[i])
    return T_obs

def distribution():
    F = [0.31, 0.53, 0.65, 0.75, 0.83, 0.89, 0.93, 0.97, 0.99, 1]
    U = random()
    i = 0
    while U > F[i]:
        i += 1
    return i

def simulation(n):
    t = T_obs()
    p_valor = 0
    for _ in range(n):
        sim = [0]*10
        for _ in range (637):
            pi = distribution()
            sim[pi] += 1
        T_sim = sum([(sim[i] - 637 * esp[i])**2 / (637 * esp[i]) for i in range(10)])
        if T_sim >= t:
            p_valor += 1
    return p_valor / n

def main():
    t = T_obs()
    chisquare = chi2.sf(t, 9)
    print(f"Estadístico de prueba: {t:.4f}")
    print(f"P-valor: {chisquare:.4f}")
    n = 10000
    p_valor = simulation(n)
    print(f"Simulación P-valor: {p_valor:.4f}")

main()
