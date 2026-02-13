import random

def probability_of_waiting_4_minutes(n): 
    count_waits_more_than_4 = 0
    count_waits_more_than_4_cashiers = [0,0,0] #sort from 1st cashier to 3er
    count_cashiers = [0,0,0] #sort from 1st cashier to 3er
    cashiers = [1, 2, 3]
    cashier_probabilities = [0.4, 0.32, 0.28]
    mean_time_cashier_1 = 3
    mean_time_cashier_2 = 4
    mean_time_cashier_3 = 5
    for i in range(1, n) :
        selected_cashier = random.choices(cashiers, weights=cashier_probabilities, k=1)[0]
        count_cashiers[selected_cashier - 1] += 1 
        if selected_cashier == 1:
            wait_time = random.expovariate(1/mean_time_cashier_1)
        elif selected_cashier == 2:
            wait_time = random.expovariate(1/mean_time_cashier_2)
        else :
            wait_time = random.expovariate(1/mean_time_cashier_3)
        if wait_time >= 4 :
            count_waits_more_than_4_cashiers[selected_cashier - 1] += 1

    for count in count_waits_more_than_4_cashiers:
        count_waits_more_than_4 += count

    probability_result = (n- count_waits_more_than_4)/n
    probability_of_waiting_more_4_minutes_cashier_1 = count_waits_more_than_4_cashiers[0]/count_waits_more_than_4
    probability_of_waiting_more_4_minutes_cashier_2 = count_waits_more_than_4_cashiers[1]/count_waits_more_than_4
    probability_of_waiting_more_4_minutes_cashier_3 = count_waits_more_than_4_cashiers[2]/count_waits_more_than_4
    
    print(f'Probability in {n} realizations of waiting less than 4 minutes :',probability_result)
    print(f'Probability of have choosen cashier 1 and wait more than 4 minutes :',probability_of_waiting_more_4_minutes_cashier_1)
    print(f'Probability of have choosen cashier 2 and wait more than 4 minutes :',probability_of_waiting_more_4_minutes_cashier_2)
    print(f'Probability of have choosen cashier 3 and wait more than 4 minutes :',probability_of_waiting_more_4_minutes_cashier_3)

def main():
    probability_of_waiting_4_minutes(1000)

if __name__ == "__main__":
    main()  