import random
import math

def pareto(a):
    u = random.random()
    return (1-u)**(1/-a)

def exponencial(lamda):
    U = 1- random.random()
    return -math.log(U)/lamda

def f(y,k,mu):
    dividendo = y **(k-1) * math.exp(-y/mu)
    divisor = math.factorial(k-1) * (mu ** k)
    return dividendo/divisor

def g(y,k,mu):
    dividendo = math.exp(-y/(k*mu)) 
    divisor = mu * k
    return dividendo/divisor

def calculate_c(k):
    dividendo = k ** k
    divisor = math.exp(k+1) * math.factorial(k-1)
    result = dividendo/divisor + 1/100
    return result

def earlang(k,mu):
    c = calculate_c(k)
    lamda = 1/(k*mu)
    while True:
        u = random.random()
        y = exponencial(lamda)
        if u < f(y,k,mu)/((g(y,k,mu) * c)):
            return y

def weibull(lamda, beta):
    u = random.random()
    return lamda * (-math.log(1 - u)) ** (1 / beta)

def simulation(n, a, mu, k, lamda, beta):
    x = 0
    y = 0
    z = 0
    for _ in range(n):
        x += pareto(a)
        y += earlang(k, mu)
        z += weibull(lamda, beta)
    print(f"Pareto: {x/n:.3f}, Erlang: {y/n:.3f}, Weibull: {z/n:.3f}")

def main():
    n = 10000
    a = 2
    mu = 2
    k = 2
    lamda = 1
    beta = 2

    simulation(n, a, mu, k, lamda, beta)

main()