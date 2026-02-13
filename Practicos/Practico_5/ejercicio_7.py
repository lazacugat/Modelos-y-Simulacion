import random
import math
import time

def inverse_transform_method():
    U = random.random()
    return math.exp(U)

def rejection_method():
    while True:
        Y = random.uniform(1, math.exp(1))
        U = random.random()
        if U < (1/Y):
            return Y

def simulate(N_sim, function):
    results = 0
    for _ in range(N_sim):
        results += function()
    return results / N_sim

def simulate_X_2(N_sim, function):
    counter = 0
    for _ in range(N_sim):
        result = function()
        if result <= 2:
            counter += 1
    return counter / N_sim
    
def main():
    N_sim = 10000
    start_time = time.time()
    result = simulate(N_sim, inverse_transform_method)
    end_time = time.time()
    print()
    print(f"Inverse Transform Method : {result:.5f}, Time: {end_time - start_time:.4f} seconds")
    start_time = time.time()
    result = simulate(N_sim, rejection_method)
    end_time = time.time()
    print(f"Rejection Method : {result:.5f}, Time: {end_time - start_time:.4f} seconds")
    print(f"Teoretical Value : {math.exp(1)-1:.5f}")
    print()
    print(f"Inverse Transform Method X <= 2 : {simulate_X_2(N_sim, inverse_transform_method):.5f}")
    print(f"Rejection Method X <= 2 : {simulate_X_2(N_sim, rejection_method):.5f}")
    print(f"Teoretical Value X <= 2 : {math.log(2):.5f}")




main()