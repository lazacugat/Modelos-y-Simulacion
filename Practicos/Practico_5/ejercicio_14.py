import random
import math

def lamda_ti(t):
    if 0 <= t or t <= 3:
        return 3 + (4/(t+1))


def lamda_tii(t):
    if 0 <= t or t <= 5:
        return (t-2)**2 - 5 * t + 17


def lamda_tiii(t):
    if 2 <= t or t <= 3:
        return (t/2) - 1
    if 3 < t or t <= 5:
        return 1 - (t/6)
    else:
        return 0


def Poisson_no_homogeneo_adelgazamiento(T, lamda_t,lamda):
    NT = 0
    Eventos = []
    U = 1- random.random()
    t =-math.log(U) / lamda
    while t <= T:
        V = random.random()
        if V < lamda_t(t) / lamda:
            NT += 1
            Eventos.append(t)
        t +=-math.log(1- random.random()) / lamda
    return NT, Eventos


def main():
    NT, eventos = Poisson_no_homogeneo_adelgazamiento(3, lamda_ti, lamda_ti(0)) 
    print("Eventos con lamda_ti:", [round(e, 3) for e in eventos])
    NT, eventos = Poisson_no_homogeneo_adelgazamiento(5, lamda_tii, lamda_tii(0))
    print("Eventos con lamda_tii:", [round(e, 3) for e in eventos])
    NT, eventos = Poisson_no_homogeneo_adelgazamiento(4, lamda_tii, lamda_tiii(3))
    print("Eventos con lamda_tiii:", [round(e, 3) for e in eventos])

main()