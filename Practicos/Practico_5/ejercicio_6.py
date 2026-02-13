import random
import time


def inverse_transform_method(n):
    U = random.random()
    return U ** (1/n)

def rejection_method(n):
    while True:
        Y = random.random()
        U = random.random()
        if U < Y ** (n-1):
            return Y

def max_method(n):
    maximum = 0
    for i in range(n):
        xi = random.random()
        maximum = max(maximum, xi)
    return maximum

def simulate(N_sim, n, function):
    results = 0
    for _ in range(N_sim):
        results += function(n)
    return results / N_sim

def main():
    N_sim = 10000
    n = [3,15,100]
    for i in n:
        print()
        print(f"Simulating for n = {i}")
        start_time = time.time()
        result = simulate(N_sim, i, inverse_transform_method)
        end_time = time.time()
        print(f"Inverse Transform Method : {result:.3f}, Time: {end_time - start_time:.4f} seconds")

        start_time = time.time()
        result = simulate(N_sim, i, rejection_method)
        end_time = time.time()
        print(f"Rejection Method : {result:.3f}, Time: {end_time - start_time:.4f} seconds")

        start_time = time.time()
        result = simulate(N_sim, i, max_method)
        end_time = time.time()
        print(f"Max Method : {result:.3f}, Time: {end_time - start_time:.4f} seconds")

main()
