import random
import math

def f():
    y = -math.log(1-random.random())
    u = random.random()
    return u**(1/y)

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