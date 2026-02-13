import random

def udiscreta(n):
  U = random.random()
  return int(n * U) + 1

def ejercicio1a() :
    p_list = [0.05, 0.1, 0.2, 0.3, 0.35]
    q = [0.2] * 5
    c = max([p_list[i] / q[i] for i in range(5)])
    acepted = False
    while not acepted:
        Y = udiscreta(5)
        U = random.uniform(0, 1)
        if U < p_list[Y-1] / (c * q[Y-1]):
            acepted = True
            return Y-1
        
def ejercicio1b(N_simulations):
    results = [0] * 5
    mean = 0
    for _ in range(N_simulations):
        Y = ejercicio1a()
        results[Y] += 1/N_simulations
    for i in range(5):
        mean += i * results[i]
    print("Estimación de valor esperado metodo de aceptación y rechazo: ", mean)

def ejercicio2a():
    U = random.random()
    if U < 0.35:
        return 4
    elif U < 0.65:
        return 3
    elif U < 0.85:
        return 2
    elif U < 0.95:
        return 1
    else:
        return 0

def ejercicio2b(N_simulations):
    mean = 0
    for _ in range(N_simulations):
        Y = ejercicio2a()
        mean += Y / N_simulations
    print("Estimación de valor esperado transformada inversa mejorada: ", mean)

def ejercicio3a():
    mean = 0
    p_list = [0.05, 0.1, 0.2, 0.3, 0.35]
    for i in range(5):
        mean += i * p_list[i]
    print("Valor esperado teórico: ", mean)

def main():
    N_simulations = 10000
    ejercicio1b(N_simulations)
    ejercicio2b(N_simulations)
    ejercicio3a()



main()