import random

def probability_of_winning(n): 
    winners = 0
    for i in range(1, n) :
        U = random.uniform(0,1)
        w1 = random.uniform(0,1)
        w2 = random.uniform(0,1)
        if U < 0.5 :
            result = w1 + w2
        else :
            W3 = random.uniform(0,1)
            result = w1 + w2 + W3
        if result >= 1 :
            winners += 1
    probability = winners / n
    print(f'Probability in {n} realizations :',probability)

def main():
    probability_of_winning(100)
    probability_of_winning(1000)
    probability_of_winning(10000)
    probability_of_winning(100000)
    probability_of_winning(1000000)

if __name__ == "__main__":
    main()                                                                      