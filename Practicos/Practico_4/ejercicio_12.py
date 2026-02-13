import random
import math

def QueDevuelve1(p1, p2):
    X = int(math.log(1 - random.random()) / math.log(1 - p1)) + 1
    Y = int(math.log(1 - random.random()) / math.log(1 - p2)) + 1
    return min(X, Y)

def QueDevuelve2(p1, p2):
    p = 1 - (1 - p1)*(1 - p2)
    return int(math.log(1 - random.random()) / math.log(1 - p)) + 1

def mean(Nsim) :
    results1 = 0
    results2 = 0
    for _ in range(Nsim):
        results1 += QueDevuelve1(0.2, 0.5)/Nsim
        results2 += QueDevuelve2(0.2, 0.5)/Nsim
    print("Mean of original QueDevuelve: ", results1/Nsim)
    print("Mean of modified QueDevuelve: ", results2/Nsim)

def main():
    N_sim = 10000
    mean(N_sim)

main()

