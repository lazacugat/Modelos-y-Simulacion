import random
import numpy

# Simulation program to estimate the expectation and standard deviation of the total number of attempts to get all possible sums of two dice

def udiscreta(n):
  U = random.random()
  return int(n * U) + 1

def throw_2_dices():
  return udiscreta(6), udiscreta(6)

def simulate_experiment_A():
    expected = [i for i in range(2, 13)]
    results = [0] * 11  
    attempts = 0
    while results != expected:  
        dice1, dice2 = throw_2_dices()
        results[dice1 + dice2 - 2] = dice1 + dice2
        attempts += 1
    return attempts

def estimate_probability(num_experiments):
    attempts_counts = [0] * num_experiments
    for i in range(num_experiments):
        attempts = simulate_experiment_A()
        attempts_counts[i] = attempts
    mean = numpy.mean(attempts_counts)
    std_deviation = numpy.std(attempts_counts)
    return mean, std_deviation

# Simulation program to calculate the probability of geting all possible sums of two dice in at least 15 attempts

def estimate_probability_at_least_15_attemps(num_experiments):
    total_attempts = 0
    for _ in range(num_experiments):
        attempts = simulate_experiment_A()
        if attempts >= 15:
            total_attempts += 1
    return total_attempts / num_experiments

# Simulation program to calculate the probability of geting all possible sums of two dice in at most 9 attempts

def estimate_probability_at_most_9_attemps(num_experiments):
    total_attempts = 0
    for _ in range(num_experiments):
        attempts = simulate_experiment_A()
        if attempts <= 9:
            total_attempts += 1
    return total_attempts / num_experiments

def main():
    iteration_list = [100, 1000, 10000, 100000]
    for iterations in iteration_list:
        mean,std_deviation = estimate_probability(iterations)
        print(f"Estimated mean: {mean}, Estimated std_deviation: {std_deviation} after {iterations} iterations")
        probability_15 = estimate_probability_at_least_15_attemps(iterations)
        print(f"Estimated probability of at least 15 attempts after {iterations} iterations: {probability_15}")
        probability_9 = estimate_probability_at_most_9_attemps(iterations)
        print(f"Estimated probability of at most 9 attempts after {iterations} iterations: {probability_9}")
        print()

main()