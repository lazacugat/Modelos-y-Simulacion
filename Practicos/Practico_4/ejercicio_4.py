import random
import time

# Rejection method with discrete uniform, finding the optimal bound 'c'.

def udiscreta(n):
    U = random.random()
    return int(n * U) + 1

def rejection_method_optimal_c(N_simulations):
    p_list = [0.11, 0.14, 0.09, 0.08, 0.12, 0.10, 0.09, 0.07, 0.11, 0.09]
    q = [0.1] * 10
    c = max([p_list[i] / q[i] for i in range(10)])
    results = [0] * 10
    for i in range(N_simulations):
        acepted = False
        while not acepted:
            Y = udiscreta(10)
            U = random.uniform(0, 1)
            if U < p_list[Y-1] / (c * q[Y-1]):
                acepted = True
                results[Y-1] += 1/N_simulations
    return results

# Rejection method with discrete uniform, using a larger bound 'c'.

def rejection_method_larger_c(N_simulations):
    p_list = [0.11, 0.14, 0.09, 0.08, 0.12, 0.10, 0.09, 0.07, 0.11, 0.09]
    q = [0.1] * 10
    c = 3
    results = [0] * 10
    for i in range(N_simulations):
        acepted = False
        while not acepted:
            Y = udiscreta(10)
            U = random.uniform(0, 1)
            if U < p_list[Y-1] / (c * q[Y-1]):
                acepted = True
                results[Y-1] += 1/N_simulations
    return results

# Optimized inverse transform method.

def inverse_transform(N_simulations):
    results = [0] * 10
    for i in range(N_simulations):
        U = random.random()
        if U < 0.14:
            results[1] += 1/N_simulations
        elif U < 0.26:
            results[4] += 1/N_simulations
        elif U < 0.37:
            results[0] += 1/N_simulations
        elif U < 0.48:
            results[8] += 1/N_simulations
        elif U < 0.58:
            results[5] += 1/N_simulations
        elif U < 0.67:
            results[2] += 1/N_simulations
        elif U < 0.76:
            results[6] += 1/N_simulations
        elif U < 0.85:
            results[9] += 1/N_simulations
        elif U < 0.93:
            results[3] += 1/N_simulations
        else:
            results[9] += 1/N_simulations
        return results
    
# ver aca que onda

def urn_simulation(N_simulations):
    D = [1,2,5,6,9]
    C = [1,2,2,2,2,3,3,3,3,3,3,3,3,3,4,4,4,4,4,4,4,4,5,5,7,7,7,7,7,7,7,7,7,8,8,8,8,8,8,8,9,10,10,10,10,10,10,10,10,10]
    results = [0] * 10
    for _ in range(N_simulations):
        U  = random.random()
        if U < 0.5:
            U = int(random.random() * 5)
            results[D[U]-1] += 1/N_simulations
        else :
            U = int(random.random() * 50)
            results[C[U]-1] += 1/N_simulations
    return results

def main():
    N_simulations = 10000

    start_time = time.time()
    result = rejection_method_optimal_c(N_simulations)
    end_time = time.time()
    print(f"Time taken (optimal c): {end_time - start_time:.6f} seconds")

    start_time = time.time()
    result = rejection_method_larger_c(N_simulations)
    end_time = time.time()
    print(f"Time taken (larger c): {end_time - start_time:.6f} seconds")

    start_time = time.time()
    result = inverse_transform(N_simulations)
    end_time = time.time()
    print(f"Time taken (inverse transform): {end_time - start_time:.6f} seconds")

    start_time = time.time()
    result = urn_simulation(N_simulations)
    end_time = time.time()
    print(f"Time taken (urn simulation): {end_time - start_time:.6f} seconds")

main()