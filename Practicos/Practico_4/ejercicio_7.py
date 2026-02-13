import random 
import math

def poisson(lamda):
    i = 0
    p = math.exp(-lamda)
    F = p 
    U = random.random()
    while U >= F:
        i += 1
        p *= lamda/i
        F += p
    return i

def improved_poisson(lamda):
    p = math.exp(-lamda) 
    F = p
    for j in range(1, int(lamda) + 1):
        p *= lamda / j
        F += p
    U = random.random()
    if U >= F:
        j = int(lamda) + 1
        while U >= F:
            p *= lamda / j; F += p
            j += 1
        return j - 1
    else:
        j = int(lamda)
        while U < F:
            F -= p; p *= j/lamda
            j -= 1
        return j+1
    

def poisson_greater_than_2(N_simulations, lamda):
    successes = 0
    for _ in range(N_simulations):
        l = poisson(lamda)
        if(l > 2):
            successes += 1
    return successes/N_simulations


def improved_poisson_greater_than_2(N_simulations, lamda):
    successes = 0
    for _ in range(N_simulations):
        l = improved_poisson(lamda)
        if(l > 2):
            successes += 1
    return successes/N_simulations

def main():
    N_simulations = 1000
    lamda = 10
    print("P(Y>2) with Poisson is: ", poisson_greater_than_2(N_simulations, lamda))
    print("P(Y>2) with Improved Poisson is: ", improved_poisson_greater_than_2(N_simulations, lamda))

main()


