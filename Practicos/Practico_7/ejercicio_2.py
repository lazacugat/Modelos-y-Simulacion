from random import random

def distribution():
    U = random()
    if U < 1/6:
        return 1
    if U < 2/6:
        return 2
    if U < 3/6:
        return 3
    if U < 4/6:
        return 4
    if U < 5/6:
        return 5
    else:
        return 6

def T():
    data = [158,172,164,181,160,165]
    T_obs = sum([(data[i] - 1000 * (1/6))**2 / (1000 * (1/6)) for i in range(6)])
    return T_obs

def simulation(n):
    T_obs = T()
    p_valor = 0
    for _ in range(n):
        sim = [0]*6
        for _ in range (1000):
            pi = distribution()
            sim[pi-1] += 1
        T_sim = sum([(sim[i] - 1000 * (1/6))**2 / (1000 * (1/6)) for i in range(6)])
        if T_sim >= T_obs:
            p_valor += 1
    return p_valor / n

def main():
    n = 10000
    p_valor = simulation(n)
    print('p valor: ', p_valor)

main()