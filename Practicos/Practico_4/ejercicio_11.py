import random

def simulate(lambdaX):
    x = 1
    U = random.random()
    while U >= lambdaX:
        x += 1
        U = random.random()
    return x

def x_tasa_discreta(p,**kwargs):
    """
    Metodo de la tasa discreta
    """

    k = 1
    sum = 1
    l = 1
    while True:
        u = random.random()
        if k == 1:
            pass
        else:
          sum -= p(x=k-1,**kwargs)
          # sum -= l*sum
        l = p(x=k,**kwargs)/sum
        if u < l:
            return k
        k += 1
    


