import random
import time

# Binomial Inverse Transform Method

def binomial_inverse_transform(n,p):
    c = p / (1- p)
    prob = (1- p) ** n
    F = prob
    i=0
    U = random.random()
    while U >= F:
        prob *= c * (n-i) / (i+1)
        F += prob
        i += 1
    return i

# Binomial Simulation Method

def binomial_simulation(n,p) :
    successes = 0
    for _ in range(n):
        U = random.random()
        if U <= p:
            successes += 1
    return successes

def compare_methods(n, p, N_simulations):
    start_time = time.time()
    for _ in range(N_simulations):
        binomial_inverse_transform(n, p)
    end_time = time.time()
    print("Execution time of the inverse transform method: ", end_time - start_time)
    start_time = time.time()
    for _ in range(N_simulations):
        binomial_simulation(n, p)
    end_time = time.time()
    print("Execution time of the binomial simulation method: ", end_time - start_time)

def check_results(n, p, N_simulations):
    results_inverse_transform = [0] * (n + 1)
    results_simulation = [0] * (n + 1)
    for _ in range(N_simulations):
        i = binomial_inverse_transform(n, p)
        j = binomial_simulation(n, p)
        results_simulation[j] += 1 / N_simulations
        results_inverse_transform[i] += 1 / N_simulations
    print("Results of the binomial simulation: ", [round(x, 3) for x in results_simulation])
    print("Results of the inverse transform: ", [round(x, 3) for x in results_inverse_transform])

def main():
    n  = 10
    p = 0.3
    N_simulations = 10000
    compare_methods(n, p, N_simulations)
    check_results(n, p, N_simulations)


main()