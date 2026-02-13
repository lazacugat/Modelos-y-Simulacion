from numpy.random import uniform
from math import exp, pi, sqrt
from random import random, randint



def juego_dados(N):
    wins = 0
    for _ in range(N):
        U = randint(1,6)
        if(U == 1 or U == 6):
            score = 2 * randint(1,6)
        else:
            score = randint(1,6) + randint(1,6) 

        if(score > 6):
            wins += 1

    return wins/N

print(juego_dados(100000000))
