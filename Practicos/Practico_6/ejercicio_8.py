import numpy as np
from itertools import product

def bootstrap_1(muestra):
    n = len(muestra)
    S = list()
    n_bs = n * n
    for bootstrap_sample in product(muestra, repeat=n):
        X = sum(bootstrap_sample) / n
        h = sum((x - X) ** 2 for x in bootstrap_sample) / (n - 1)
        S.append(h)
    S_2 = sum(S) / n_bs
    var = sum((s - S_2) ** 2 for s in S) / (n_bs - 1)
    return var

def bootstrap_2(muestra):
    n = len(muestra)
    S = list()
    n_bs = n * 6 
    for _ in range(n_bs):
        bootstrap_sample = np.random.choice(muestra, size=n)
        X = sum(bootstrap_sample) / n
        h = sum((x - X) ** 2 for x in bootstrap_sample) / (n - 1)
        S.append(h)
    S_2 = sum(S) / n_bs
    var = sum((s - S_2) ** 2 for s in S) / (n_bs - 1)
    return var

def main():
    muestra = [1,3]
    var = bootstrap_1(muestra)
    print(f"Estimación de la varianza = {var:.4f}")
    muestra = [5, 4, 9, 6, 21, 17, 11, 20, 7, 10, 21, 15, 13, 16, 8]
    var = bootstrap_2(muestra)
    print(f"Estimación de la varianza = {var:.4f}")


main()