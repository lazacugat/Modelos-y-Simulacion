import random
import math

def eventosPoisson1(lamda,T):
    t =0
    NT=0
    Eventos=[]
    while t<T:
        U=1-random.random()
        t+=-math.log(U)/ lamda
        if t<=T:
            NT+=1
            Eventos.append(t)
    return NT,Eventos

def main():
    NT,events = eventosPoisson1(5,1)
    passengers = 0
    for i in range(NT):
        passengers += random.randint(20,40)
    print(f"Total de pasajeros: {passengers}")

main()