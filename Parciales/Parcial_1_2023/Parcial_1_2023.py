import random
import math

def random_numbers_game(n):
    probabilidad_A_menor_2 = 0 
    for i in range(n):
        winner = False
        jugadas = 0
        while not winner:
            jugadas += 1
            U = random.uniform(0, 1)
            V = random.uniform(0, 1)
            if U > 0.5 and V < 0.5:
                winner = True
                if jugadas <= 2:
                    probabilidad_A_menor_2 += 1
            elif U < 0.5 and V > 0.5:
                winner = True
    print("La probabilidad de que A gane en menos de 2 jugadas es: ", probabilidad_A_menor_2/n)

#---------------------------------

def h(x):
    return (6*x - 3)/((6*x-3) - math.exp(6*x-3)) * 6

def monte_carlo_0(n) :
    sum = 0
    for i in range (1,n) :
        ui = random.uniform(0,1)
        sum += h(ui)
    return sum/n


#----------------------------------

def g(x):
    return ((1/x-2) ** 3) * math.exp(-(1/x-2)**3) * 1/(x**2)

def monte_carlo_1(n) :
    sum = 0
    for i in range (1,n) :
        ui = random.uniform(0,1)
        sum += g(ui)
    return sum/n


def main() :
    random_numbers_game(100000)
    print(monte_carlo_0(1000000))

if __name__ == "__main__":
    main()