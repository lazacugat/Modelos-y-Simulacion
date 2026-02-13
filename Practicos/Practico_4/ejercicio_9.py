import random
import math

def simular_geom_inversa(p):
    u = random.random()
    i = 1
    while True:
        F_i = 1 - (1 - p)**i
        if F_i >= u:
            return i
        i += 1

def geometrica(p):
    U = random.random()
    return int(math.log(1 - U) / math.log(1 - p)) + 1

def main():
    p = 0.2
    n = 10000

    resultado_geometrica1 = 0
    resultado_geometrica2 = 0
    
    for _ in range(n):
        resultado_geometrica1 += geometrica(p)
        resultado_geometrica2 += simular_geom_inversa(p)

    print(f"Resultado de una ejecución de geometrica1: {resultado_geometrica1/n}")
    print(f"Resultado de una ejecución de geometrica2: {resultado_geometrica2/n}")

main()