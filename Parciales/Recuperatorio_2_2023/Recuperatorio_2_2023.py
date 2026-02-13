import random
import numpy
import math
# ejercicio 1

def initialize_cards():
    cards = list(range(1, 11))
    N = len(cards)
    for j in range(N - 1):
        index = int((N-j) * random.random()) + j
        cards[j], cards[index] = cards[index], cards[j]
    return cards

def choose_card(cards):
    N = len(cards)
    index = int(N * random.random())
    return cards[index]

def game():
    cards = initialize_cards()
    length = len(cards)
    while length > 1:
        chosen_card = choose_card(cards)
        if chosen_card == cards[0]:
            return 10 - length + 1
        cards.pop(0)
        length -= 1
    return 10

def simulate_experiment(num_iterations):
    results = [0] * 10
    for _ in range(num_iterations):
        m = game()
        results[m-1] += m/ num_iterations
    mean2 = numpy.mean(results)
    print("Mean2:", mean2)
    return results

# ejercicio 2

def exponencial(lamda):
    U = 1 - random.random()
    return -math.log(U) / lamda

def composicion():
    U = random.random()
    alpha = (6/5) / (33/10)
    if U < alpha:
        return exponencial(4)
    else:
        return exponencial(3)

def simulate_composition(num_iterations):
    results = 0
    for _ in range(num_iterations):
        Y = composicion()
        results += Y
    return results / num_iterations


def main():
    num_iterations = 10000
    result = simulate_experiment(num_iterations)
    print("Simulation results:")
    print(result)
    print(simulate_composition(num_iterations))
  
main()