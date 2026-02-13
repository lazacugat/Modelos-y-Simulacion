import numpy as np

def bootstrap(muestra):
    count = 0
    n = len(muestra)
    mu = sum(muestra) / n
    n_bs = 10**5
    for i in range(n_bs):
        bootstrap_sample = np.random.choice(muestra, size=n)
        if abs(sum(bootstrap_sample) / n - mu) < 5:
            count += 1
    return count / n_bs

def main():
    muestra = [56, 101, 78, 67, 93, 87, 64, 72, 80, 69]
    p = bootstrap(muestra)
    print(f"Estimación de p = {p:.4f}")

main()