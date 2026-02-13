import random
import numpy

def P(j):
    return ((1/2)**(j+1)) + (((1/2)*(2**(j-1)))/(3**j))

def mean(Nsim) :
    results = [0] * Nsim
    for i in range(Nsim):
        xi = simulation()
        results[i] = xi
    mean = numpy.mean(results)
    return mean

def simulation():
    U = random.random()
    j = 1
    p = P(j)
    F = p
    while U >= F:
        j += 1
        p = P(j)
        F += p
    return j
    
def main():
    Nsim = 1000
    print(mean(Nsim))

main()
        