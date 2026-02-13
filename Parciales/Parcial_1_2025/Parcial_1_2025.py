import random
import math

# Ejercicio 1

def f(x) :
    return math.sqrt(1+6*x + math.sqrt(1+6*x)) * 6

def monte_carlo_0_1(n) :
    sum = 0
    for i in range (1,n) :
        ui = random.uniform(0,1)
        sum += f(ui)
    return sum/n

# Ejercicio 2
# Resultados de la simulación de un juego probabilístico
# | N de sim |    p    |
# |----------|---------|
# |   100    |   38%   |
# |   1000   |  36.9%  |
# |   10000  |  36.68% |

def juego() :
    suma_acumulada = 0
    numeros_aleatorios_sumados = 0
    while suma_acumulada <= 1:
        U  = random.uniform(0,1)
        numeros_aleatorios_sumados += 1
        suma_acumulada += U
    return numeros_aleatorios_sumados

def pares(N):
    impares = 0
    for _ in range(N):
        numeros_generados = juego()
        if numeros_generados % 2 != 0:
            impares += 1
    return impares / N

def main():
    print('El valor esperado de la integral I en 1000 iteraciones es:', round(monte_carlo_0_1(1000), 6))
    print('El valor esperado de la integral I en 10000 iteraciones es:', round(monte_carlo_0_1(10000), 6))
    print('El valor esperado de la integral I en 100000 iteraciones es:', round(monte_carlo_0_1(100000), 6))
    print('La probabilidad estimada de que el numero de lanzamientos sea impar en 100 iteraciones es:', round(pares(100), 6))
    print('La probabilidad estimada de que el numero de lanzamientos sea impar en 1000 iteraciones es:', round(pares(1000), 6))
    print('La probabilidad estimada de que el numero de lanzamientos sea impar en 10000 iteraciones es:', round(pares(10000), 6))


if __name__ == "__main__":
    main()