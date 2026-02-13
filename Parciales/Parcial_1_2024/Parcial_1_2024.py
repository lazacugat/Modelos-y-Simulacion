import random
import math

def f(x):
    return 1/ ((1/x**2) * math.log(1/x + 1) * x**2)

def monte_carlo_0_1(n) :
    sum = 0
    for i in range (1,n) :
        ui = random.uniform(0,1)
        sum += f(ui)
    return sum/n


print('El valor esperado de la integral a es:', round(monte_carlo_0_1(1000), 6))
print('El valor esperado de la integral a es:', round(monte_carlo_0_1(10000), 6))
print('El valor esperado de la integral a es:', round(monte_carlo_0_1(100000), 6))

