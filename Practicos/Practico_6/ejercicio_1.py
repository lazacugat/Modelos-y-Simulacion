from random import random
from math import sqrt, log

def Normal_rechazo(mu=0, sigma=1):
    while True:
        Y1 = -log(random())
        Y2 = -log(random())
        if Y2 >= (Y1 - 1) ** 2 / 2:
            if random() < 0.5:
                return Y1 * sigma + mu
            return -Y1 * sigma + mu

def Media_Muestral_X():
    Media = Normal_rechazo()
    Scuad, n = 0, 1
    while n <= 100 or sqrt(Scuad / n) > 0.1:
        n += 1
        X = Normal_rechazo()
        MediaAnt = Media
        Media = Media + (X - Media) / n
        Scuad = Scuad * (1-1/(n-1)) + n * (Media - MediaAnt) ** 2
    return n, Media, Scuad

def main ():
    n, Media, Scuad = Media_Muestral_X()
    print(f"Media muestral: {Media}")
    print(f"Desviación estándar muestral: {sqrt(Scuad / (n - 1))}")
    print(f"Número de muestras: {n}")

main()