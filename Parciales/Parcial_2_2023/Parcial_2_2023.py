import random
import math

# ejercicio 1

def transformada():
    U = random.random()
    if U <= 0.24 :
        return 0
    elif U <= 0.33 :
        return 1
    elif U <= 0.64 :
        return 2
    else:
        return 3

# ejercicio 2

def transformada_inversa():
    U = random.random()
    if U < 1/2:
        return 4 * U
    else:
        return 1 / (1-U)

def simulacion1(n):
    result = 0
    for _ in range(n):
        Y = transformada_inversa()
        if Y <= 3:
            result += 1
    return result / n

# ejercicio 3

def geom(p):
    U = random.random()
    return int(math.log(1-U) / math.log(1 - p)) + 1

def f(x):
    return ((3/5) * ((2/5)**(x-1))) / (1 - ((2/5) **20))

def g(x):
    return ((3/5) * ((2/5) ** (x-1)))

def aceptacion():
    Y = geom(3/5)
    U = random.random()
    c = 1.00001
    if U < f(Y) / (c * g(Y)):
        return Y

def simulacion(n):
    result  = [0] * 20
    for _ in range(n):
        Y = aceptacion()
        result[Y-1] += 1
    return result

# ejercicio 4

def exponencial(lamda):
    U = 1 - random.random()
    return -math.log(U) / lamda

def simulacion_clientes():
    cantidad_clientes = 1000
    p_reclamo_ = 0.05
    media_reclamos = 800
    total_monto = 0
    for _ in range(cantidad_clientes):
        U = random.random()
        if U <= p_reclamo_:
            Y = exponencial(1 / media_reclamos)
            total_monto += Y
    return total_monto

def simulacion_50000():
    resultado = 0
    for _ in range(10000):
        simulacion = simulacion_clientes()
        if 50000 < simulacion :
            resultado += 1
    return resultado / 10000

def main():
    print("Ejercicio 1", transformada())
    print("Ejercicio 2", simulacion1(10000))
    print("Ejercicio 3", simulacion(10000))
    print("Ejercicio 4", simulacion_50000())

main()