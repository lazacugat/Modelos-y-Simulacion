from random import random

def distribution():
    U = random()
    if U < 0.25:
        return 0
    if U < 0.75:
        return 1
    else:
        return 2

def T(dist):
    data = [141,291,132]
    T_obs = sum([(data[i] - 564 * dist[i])**2 / (564 * dist[i]) for i in range(3)])
    return T_obs

def simulation(n, dist):
    T_obs = T(dist)
    p_valor = 0
    for _ in range(n):
        sim = [0]*3
        for _ in range (564):
            pi = distribution()
            sim[pi] += 1
        T_sim = sum([(sim[i] - 564 * dist[i])**2 / (564 * dist[i]) for i in range(3)])
        if T_sim >= T_obs:
            p_valor += 1
    return p_valor / n

def main():
    dist = [0.25, 0.5, 0.25]
    n = 10000
    p_valor = simulation(n, dist)
    print('p valor: ', p_valor)

main()