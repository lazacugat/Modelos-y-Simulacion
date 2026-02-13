from random import random
from math import exp,sqrt

# Para el ejercicio i

def g(x) : 
    return exp(x) / sqrt(2 * x)

# Para el ejercicio ii

def h(x):
    return x**2 * exp(-x**2)

def s(y):
    return 2*(1 / y**2) * h((1 / y) - 1)

def Media_Muestral_X(f):
    Media = f(random())
    Scuad, n = 0, 1
    while n <= 100 or sqrt(Scuad / n) > 0.01:
        n += 1
        X = f(random())
        MediaAnt = Media
        Media = Media + (X - Media) / n
        Scuad = Scuad * (1-1/(n-1)) + n * (Media - MediaAnt) ** 2
    return Media

def main():
    print(f"Simulación de la integral: {Media_Muestral_X(g)}")
    print(f"Simulación de la integral: {Media_Muestral_X(s)}")


main()