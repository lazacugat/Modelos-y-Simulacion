import random
import math

def f(x) : 
    return (1 -x**2)**(3/2)

def monte_carlo_0_1(n) :
    sum = 0
    for i in range (1,n) :
        ui = random.uniform(0,1)
        sum += f(ui)
    print(sum/n)

def g(x) :
    return x/((x**2)-1)

def monte_carlo_a_b(a,b,n) :
    sum = 0
    for i in range (1,n) :
        ui = random.uniform(0,1)
        sum += g((b-a)*ui+a)
    print(sum*(b-a)/n)

def h(x) :
    return x*(1+x**2)**(-2)

def monte_carlo_0_inf(n) :
    sum = 0
    for i in range (1,n) :
        ui = random.uniform(0,1)
        sum += h(1/ui - 1) / ui**2
    print(sum/n)

def p(x) :
    return math.exp(-x**2)

def monte_carlo_minus_inf_inf(n) :
    sum = 0
    for i in range (1,n) :
        ui = random.uniform(0,1)
        sum += p(1/ui - 1) / ui**2
    print(2*sum/n)

def t(x,y) :
    return math.exp((x+y)**2)

def monte_carlo_multiple_variable(n) :
    sum = 0
    for i in range (1,n) :
        ui = random.uniform(0,1)
        vi = random.uniform(0,1)
        sum += t(ui,vi)
    print(sum/n)

def main():
    monte_carlo_0_1(1000)
    monte_carlo_0_1(5000)
    monte_carlo_0_1(10000)
    monte_carlo_a_b(2,3,1000)
    monte_carlo_a_b(2,3,5000)
    monte_carlo_a_b(2,3,10000)
    monte_carlo_0_inf(1000)
    monte_carlo_0_inf(5000)
    monte_carlo_0_inf(10000)
    monte_carlo_minus_inf_inf(1000)
    monte_carlo_minus_inf_inf(5000)
    monte_carlo_minus_inf_inf(10000)
    monte_carlo_multiple_variable(1000)
    monte_carlo_multiple_variable(5000)
    monte_carlo_multiple_variable(10000)
   
    

if __name__ == "__main__":
    main()       

