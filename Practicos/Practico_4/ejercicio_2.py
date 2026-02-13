import random
import math
import time
import numpy

# Approximate function using Monte Carlo method

def udiscreta(n):
  U = random.random()
  return int(n * U) + 1

def g(i,N) :
    return math.exp(i/N)

def estimate_S(N,M_aprox) :
    total = [0] * M_aprox
    for i in range (M_aprox) :
        xi = udiscreta(N)
        total[i] = g(xi,N)
    mean = numpy.mean(total)
    return mean * N

# Function to calculate S(10000) using the exact method for the first 100 terms

def S_100() :
    total = 0
    for i in range(1, 101):
        total += g(i,10000)
    return total

# Exact function to calculate S(N)

def S(N) :
    total = 0
    for i in range (1,N) :
        total += g(i,N)
    return total

def main():
    N = 10000

    start_time = time.time()
    aproximation = estimate_S(N, 100)
    end_time = time.time()
    print(f"Approximation of S({N}) = {aproximation}")
    print(f"Time taken for estimate_S({N}, 100) = {end_time - start_time:.6f} seconds")
    
    start_time = time.time()
    first_100 = S_100()
    end_time = time.time()
    print(f"Sum of first 100 = {first_100}")
    print(f"Time taken for S_100() = {end_time - start_time:.6f} seconds")
    
    start_time = time.time()
    desired_value = S(N)
    end_time = time.time()
    print(f"Exact value of S({N}) = {desired_value}")
    print(f"Time taken for S({N}) = {end_time - start_time:.6f} seconds")

main()