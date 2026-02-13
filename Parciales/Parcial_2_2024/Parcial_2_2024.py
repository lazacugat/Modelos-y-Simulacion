import random
import math

def udiscreta(n):
    U = random.random()
    return int(n * U) + 1

def rejection_method_optimal_c(p):
    length = len(p)
    q = 1/length
    c =  max(p) * length
    while True:
        Y = udiscreta(length)
        U = random.uniform(0, 1)
        if U < p[Y-1] / (c * q):
            return Y

def simulation(N_simulation, p):
    results = [0] * len(p)
    for _ in range(N_simulation):
        Y = rejection_method_optimal_c(p)
        results[Y-1] += 1
    for i in range(len(results)):
        results[i] /= N_simulation
    return results

def inverse_transform():
    U = random.random()
    if U < 2/3:
        return math.sqrt(((3 * U)/2)**3)
    else:
        return 3 * U - 1

def P_4(N):
    results = 0
    for _ in range(N):
        Y = inverse_transform()
        if Y > 4 : 
            results += 1
    return results / N

def hot_dog(T):
    interv = [1,2,6,8,9]
    lamda = [10, 15, 20, 18, 14]
    j = 0 
    t =-math.log ( 1- random.random() ) / lamda[j]
    NT = 0
    Eventos = []
    while t <= T:
        if t <= interv[j]:
            V = random.random()
            if V < lamda(t) / lamda[j]:
                NT += 1
                Eventos.append(t)
            t +=-math.log(1- random.random()) / lamda[j]
        else: #t > interv[j]
            t = interv[j] + (t- interv[j]) * lamda[j] / lamda[j + 1]
            j += 1
    return NT, Eventos

def simulate_hot_dog(T,N_simulaciones):
    results = 0
    for i in range(N_simulaciones):
        results += hot_dog(T)[0]
    return results / N_simulaciones

        
def main():
    N_simulation = 10000
    p = [0.13, 0.22, 0.35, 0.3]
    results = simulation(N_simulation, p)
    print("Resultados de la simulación:")
    print(results)
    print("Probabilidad de que Y > 4:", P_4(N_simulation))
    print(hot_dog(9))
    print("Simulación de hot dog:", simulate_hot_dog(9, N_simulation))

main()