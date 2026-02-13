import random
import math

NV_MAGICCONST = 4 * math.exp(-0.5) / math.sqrt(2.0)


def exponencial(lamda):
    U = 1- random.random()
    return -math.log(U)/lamda

def generate_normal_va_with_exponential(mu, sigma):
    acepted = False
    while acepted == False:
        Y1 = exponencial(1)
        Y2 = exponencial(1)
        if Y2 - ((Y1-1)**2)/2 > 0:
            acepted = True
    U = random.random()
    if U <= 0.5:
        return mu + sigma * Y1
    else:
        return mu + sigma * (-Y1)

def generate_normal_va_with_polar_method(mu, sigma):
    Rcuadrado =-2 * math.log( 1- random.random() )
    Theta= 2 * math.pi * random.random()
    X= math.sqrt(Rcuadrado) * math.cos(Theta)
    Y= math.sqrt(Rcuadrado) * math.sin(Theta)
    return (X * sigma + mu, Y * sigma + mu)

def generate_normal_va_with_rate_of_uniform(mu, sigma):
    while 1:
        u1 = random.random()
        u2 = 1.0- random.random()
        z = NV_MAGICCONST * (u1- 0.5) / u2
        zz = z * z / 4.0
        if zz <=-math.log(u2):
            break
    return mu + z * sigma

def simulation(n):
    expo = [0]*n
    polar1 = [0]*n
    uniform = [0]*n
    mu = 0
    sigma = 1
    for i in range(n):
        expo[i] = generate_normal_va_with_exponential(mu, sigma)
        polar1[i],polar = generate_normal_va_with_polar_method(mu, sigma)
        uniform[i] = generate_normal_va_with_rate_of_uniform(mu, sigma)
    expo_mean = numpy.mean(expo)
    polar_mean = numpy.mean(polar1)
    uniform_mean = numpy.mean(uniform)
    expo_var = numpy.var(expo)
    polar_var = numpy.var(polar1)
    uniform_var = numpy.var(uniform)
    print(f"Exponencial Mean: {expo_mean:.3f}, Var: {expo_var:.3f}")
    print(f"Polar Mean: {polar_mean:.3f}, Var: {polar_var:.3f}")
    print(f"Uniform Mean: {uniform_mean:.3f}, Var: {uniform_var:.3f}")

def main():
    n = 10000
    simulation(n)

main()