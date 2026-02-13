import random
import numpy

def ejercicio1():
    while True:
        Y = random.random()
        U = random.random()
        if U < 16 * ((Y ** 2) - (2 * (Y ** 3)) + (Y ** 4)):
            return Y

def valor_esperado1():
    suma = 0
    n = 10000
    for _ in range(n):
        suma += ejercicio1()
    return suma / n

def codigoX(p):
    U = random.random()
    i = 10
    F_i = p * ((1 - p) ** (i - 10))
    F = F_i
    while U >= F:
        F_i *= (1 - p)
        F += F_i
        i += 1
    return i

def esperanza2():
    suma = 0
    n = 10000
    for _ in range(n):
        suma += codigoX(0.5)
    return suma / n

def main():
    print("Ejercicio 1: Valor esperado estimado",valor_esperado1())
    print("Ejercicio 2: Esperanza estimada", esperanza2())
    
main()