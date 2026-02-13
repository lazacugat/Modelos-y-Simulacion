import random
import math


def exponencial(lamda):
    U = 1- random.random()
    return -math.log(U)/lamda

def estimate_F_M():
    maximum = 0
    for i in range(3):
        xi = exponencial(i+1)
        maximum = max(maximum, xi)
    return maximum

def estimate_F_m():
    minimum = 1000000
    for i in range(3):
        xi = exponencial(i+1)
        minimum = min(minimum, xi)
    return minimum

def main():
    F_M = 0
    F_m = 0
    for i in range(10):
        F_M = estimate_F_M()
        F_m = estimate_F_m()
        print(f"F_M: {F_M:.3f}, F_m: {F_m:.3f}")
    
main()
