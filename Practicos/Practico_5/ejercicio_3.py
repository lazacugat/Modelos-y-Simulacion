import random
import math

def exponencial(lamda):
    U = 1- random.random()
    return -math.log(U)/lamda

def f():
    u = random.random()
    if u < 0.5:
        return exponencial(1/3)
    elif u < 0.8:
        return exponencial(1/5)
    else:
        return exponencial(1/7)

def simulation(n):
    x = 0
    for _ in range(n):
        x += f()
    return x/n

def main():
    n = 10000
    result = simulation(n)
    print(f"Simulation result: {result:.3f}")

main()