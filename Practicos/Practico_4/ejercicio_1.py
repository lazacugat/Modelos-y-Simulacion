import random
import numpy

# Simulation program to estimate the expectation and variance of the total number of successes

def initialize_cards():
    cards = list(range(1, 101))
    N = len(cards)
    for j in range(N - 1):
        index = int((N-j) * random.random()) + j
        cards[j], cards[index] = cards[index], cards[j]
    return cards

def count_matches(cards):
    count = 0
    for i in range(len(cards)):
        if cards[i] == i + 1:
            count += 1
    return count

def simulate_experiment_A(num_iterations):
    matches_counts = [0] * num_iterations
    for i in range(num_iterations):
        cards = initialize_cards()
        matches = count_matches(cards)
        matches_counts[i] = matches
    mean = numpy.mean(matches_counts)
    variance = numpy.var(matches_counts)
    return mean, variance

# Simulation program to calculate the probability of the first r cards matching their indices

def check_first_r_cards_match(cards, r):
    coincidence = True
    for i in range(r):
        if cards[i] != i + 1:
            coincidence = False
            break
    return coincidence

def simulate_experiment_B(num_iterations, r):
    successes = 0
    for _ in range(num_iterations):
        cards = initialize_cards()
        if check_first_r_cards_match(cards, r):
            successes += 1
    return successes / num_iterations

# Simulation program to calculate the probability of only the first r cards matching their indices

def simulate_experiment_C(num_iterations, r):
    successes = 0
    for _ in range(num_iterations):
        cards = initialize_cards()
        if check_first_r_cards_match(cards, r):
            total_matches = count_matches(cards)
            if total_matches == r:
                successes += 1
    return successes / num_iterations


def main():
    iterations_list = [100, 1000, 10000, 100000]
    print("Results of the simulation:")
    print("Experiment A:")
    for iterations in iterations_list:
        mean,variance = simulate_experiment_A(iterations)
        print(f"Iterations: {iterations}, Mean: {mean}, Variance: {variance}")
    print("\nExperiment B:")
    r = 10
    for iterations in iterations_list:
        success_rate = simulate_experiment_B(iterations, r)
        print(f"Iterations: {iterations}, Success Rate: {success_rate}")
    print("\nExperiment C:")
    for iterations in iterations_list:
        success_rate = simulate_experiment_C(iterations, r)
        print(f"Iterations: {iterations}, Success Rate: {success_rate}")
    
main()