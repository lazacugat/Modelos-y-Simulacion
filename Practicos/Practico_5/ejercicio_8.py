import random
import time
import math

def sum_uniform():
    U = random.uniform(0, 1)
    V = random.uniform(0, 1)
    return U + V

def inverse_transform_method():
    U = random.random()
    if U < 0.5:
        return math.sqrt(2*U)
    else:
        return 2 - math.sqrt(2*(1-U))


def rejection_method():
    while True:
        Y = random.uniform(0, 2)
        U = random.uniform(0, 1)
        if Y < 1:
            F_y = 2 * Y
        else:
            F_y = 2 * (2 - Y)
        if U < F_y:
            return Y

def simulate(N_sim, function):
    results = 0
    for _ in range(N_sim):
        results += function()
    return results / N_sim

def simulate_X(N_sim, function):
    counter = 0
    for _ in range(N_sim):
        result = function()
        if result > 1.5:
            counter += 1
    return counter / N_sim

def main():
    N_sim = 10000
    print()
    start_time = time.time()
    result = simulate(N_sim, sum_uniform)
    end_time = time.time()
    print(f"Sum of two uniform variables : {result:.5f}, Time: {end_time - start_time:.4f} seconds")
    start_time = time.time()
    result = simulate(N_sim, inverse_transform_method)
    end_time = time.time()
    print(f"Inverse Transform Method : {result:.5f}, Time: {end_time - start_time:.4f} seconds")
    start_time = time.time()
    result = simulate(N_sim, rejection_method)
    end_time = time.time()
    print(f"Rejection Method : {result:.5f}, Time: {end_time - start_time:.4f} seconds")
    print(f"Teoretical Value : {1}")
    print(f"Probability of generating a number greater than 1.5 (Sum of two uniform variables): {simulate_X(N_sim, sum_uniform):.5f}")
    print(f"Probability of generating a number greater than 1.5 (Inverse Transform Method): {simulate_X(N_sim, inverse_transform_method):.5f}")
    print(f"Probability of generating a number greater than 1.5 (Rejection Method): {simulate_X(N_sim, rejection_method):.5f}")
    print(f"Teoretical Value : {0.125:.5f}")
main()