from random import random
from math import sqrt
from scipy import stats

def min_N():
    u_s = random()
    u_n = random()
    i = 2
    while u_s < u_n:
        i += 1
        u_s = u_n
        u_n = random()
    return i

def Media_Muestral_X():
    Media = min_N()
    Scuad, n = 0, 1
    while n <= 100 or sqrt(Scuad / n) > 0.01:
        n += 1
        X = min_N()
        MediaAnt = Media
        Media = Media + (X - Media) / n
        Scuad = Scuad * (1-1/(n-1)) + n * (Media - MediaAnt) ** 2
    return n, Media, Scuad

def Media_Muestral_X_c(z_alfa_2,L):
    d = L / (2* z_alfa_2)
    Media = min_N()
    Scuad, n = 0, 1
    while n <= 100 or sqrt(Scuad / n) > d:
        n += 1
        X = min_N()
        MediaAnt = Media
        Media = Media + (X - Media) / n
        Scuad = Scuad * (1-1/(n-1)) + n * (Media - MediaAnt) ** 2
    return n, Media, Scuad


def main():
    alpha = 1 - 0.95
    z_alfa_2 = stats.norm.ppf(1-alpha/2)
    L = 0.1
    n,Media, Scuad = Media_Muestral_X()
    print(f"Media muestral: {Media:.4f}, Varianza: {Scuad:.4f}, Número de muestras: {n}")
    n, Media, Scuad = Media_Muestral_X_c(z_alfa_2, L)
    print(f"Media muestral: {Media:.4f}, Varianza: {Scuad:.4f}, Número de muestras: {n}")

main()

