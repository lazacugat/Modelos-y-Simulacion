from random import random
from math import sqrt, pi, sin
from scipy import stats

def g(x):
    return sin(x) / x
def p(x):
    return g(pi + pi * x) * pi

def h(x):
    return 3 / (3 + x**(4))

def s(y):
    return (1 / y**2) * h((1 / y) - 1)

def Media_Muestral_X(f,z_alfa_2,L):
    d = L / (2* z_alfa_2)
    Media = f(random())
    Scuad, n = 0, 1
    while n <= 100 or sqrt(Scuad / n) > d:
        n += 1
        X = f(random())
        MediaAnt = Media
        Media = Media + (X - Media) / n
        Scuad = Scuad * (1-1/(n-1)) + n * (Media - MediaAnt) ** 2
        if n in [1000, 5000, 7000]:
            S = sqrt(Scuad / n)
            Intervalo = (Media - z_alfa_2 * S, Media + z_alfa_2 * S)
            print(f"Iteración {n} | Media: {Media:.4f} | Desviación estándar: {S:.4f} | IC 95%: [{Intervalo[0]:.4f}, {Intervalo[1]:.4f}]")
    print(f"Iteración {n} | Media: {Media:.4f} | Desviación estándar: {S:.4f} | IC 95%: [{Intervalo[0]:.4f}, {Intervalo[1]:.4f}]")

def main():
    alpha = 1 - 0.95
    z_alfa_2 = stats.norm.ppf(1-alpha/2)
    L = 2 * 0.001
    Media_Muestral_X(p,z_alfa_2,L)
    Media_Muestral_X(s,z_alfa_2,L)

main()