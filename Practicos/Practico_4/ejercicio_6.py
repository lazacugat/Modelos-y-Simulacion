import time
import random

# Optimized Inverse Transform Method

def inverse_transform(N_simulations):
    results = [0] * 5
    for _ in range(N_simulations):
        U = random.random()
        if U < 0.35:
            results[3] += 1/N_simulations
        elif U < 0.55:
            results[1] += 1/N_simulations
        elif U < 0.75:
            results[4] += 1/N_simulations
        elif U < 0.90:
            results[0] += 1/N_simulations
        else:
            results[2] += 1/N_simulations
    return results

# Rejection Method with binomial distribution

def binomial_simulation(n,p) :
    successes = 0
    for _ in range(n):
        U = random.random()
        if U <= p:
            successes += 1
    return successes

def q_probabilities(n,p,N_simulations):
    q = [0]*5
    for _ in range(N_simulations):
        i = binomial_simulation(n,p)
        q[i] += 1/N_simulations
    return q

def rejection_method_optimal_c(N_simulations,n,p):
    p_list = [0.15, 0.20, 0.10, 0.35, 0.2]
    q =  q_probabilities(n,p,N_simulations)
    c = max([p_list[i] / q[i] for i in range(5)])
    results = [0] * 5
    for i in range(N_simulations):
        acepted = False
        while not acepted:
            Y = binomial_simulation(n,p)
            U = random.uniform(0, 1)
            if U < p_list[Y] / (c * q[Y]):
                acepted = True
                results[Y] += 1/N_simulations
    return results

def compare_methods(n, p, N_simulations):
    start_time = time.time()
    inverse_transform(N_simulations)
    end_time = time.time()
    print("Execution time of the inverse transform method: ", end_time - start_time)
    start_time = time.time()
    rejection_method_optimal_c(N_simulations, n, p)
    end_time = time.time()
    print("Execution time of the rejection simulation method: ", end_time - start_time)

def main():
    N_simulations = 10000
    n = 4
    p = 0.45
    compare_methods(n, p, N_simulations)
    results_inverse_transform = inverse_transform(N_simulations)
    results_rejection_method = rejection_method_optimal_c(N_simulations, n, p)
    print("Results of the rejection simulation: ", [round(x, 3) for x in results_rejection_method])
    print("Results of the inverse transform: ", [round(x, 3) for x in results_inverse_transform])

main()





