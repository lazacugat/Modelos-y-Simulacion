import random
import math

def eventosPoisson(lamda,T):
    t =0
    NT =0
    Eventos=[]
    while t < T:
        U = 1 - random.random()
        t += - math.log(U)/ lamda
        if t <= T:
            NT += 1
            Eventos.append(t)
    return NT,Eventos