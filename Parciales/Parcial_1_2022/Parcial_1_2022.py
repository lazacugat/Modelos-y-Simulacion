import random
import math

def random_number_game(N):
    winners_A = 0
    for _ in range(N) :
        U_A = random.uniform(0, 1)
        V_B = random.uniform(0, 1)
        if max(U_A, V_B) > 0.6 :
            winners_A += 1
    return winners_A/N



#----------------------------------------

def f(x,y) :
    return 1-math.exp(-(x+y))

def integral_a(n) :
    sum = 0
    for i in range (1,n) :
        ui = random.uniform(0,1)
        vi = random.uniform(0,1)
        sum += f(ui,vi)
    return round(sum/n, 4)


#----------------------------------------

def g(x) :
    return x**2 * math.exp(-x**2)

def monte_carlo_0_inf(n) :
    sum = 0
    for i in range (1,n) :
        ui = random.uniform(0,1)
        sum += g(1/ui - 1) / ui**2
    return sum/n

def monte_carlo_0_1(n) :
    sum = 0
    for i in range (1,n) :
        ui = random.uniform(0,1)
        sum += g(ui)
    return sum/n

def integral_b(n) :
    return round(monte_carlo_0_inf(n) - monte_carlo_0_1(n), 4)

#------------------------------------------

def h(x) :
    return (1/x)**2 * math.exp(-(1/x)**2) * (1/(x**2))

def monte_carlo(n) :
    sum = 0
    for i in range (1,n) :
        ui = random.uniform(0,1)
        sum += h(ui)
    return sum/n

def main():
    print('La probabilidad de que el jugador A gane en 10000 juegos es:', random_number_game(10000))
    print('El valor esperado de la integral a es:', integral_a(1000))
    print('El valor esperado de la integral a es:', integral_a(10000))
    print('El valor esperado de la integral a es:', integral_a(100000))
    print('El valor esperado de la integral a es:', integral_a(1000000))
    print('El valor esperado de la integral b es:', integral_b(1000))
    print('El valor esperado de la integral b es:', integral_b(10000))
    print('El valor esperado de la integral b es:', integral_b(100000))
    print('El valor esperado de la integral b es:', integral_b(1000000))
    print('El valor esperado de la integral c es:', round(monte_carlo(100000), 4))


if __name__ == "__main__":
    main()