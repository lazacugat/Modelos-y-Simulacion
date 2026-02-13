import random
from math import sin, pi, log
import matplotlib.pyplot as plt

# ------------------ Random Generators ------------------

def lcg(seed : int):
    m = 4294967296
    a = 1664525
    c = 1013904223
    state = seed
    while True:
        state = (a * state + c) % m
        yield state / m

def xorshift(seed : int):
    state = seed
    while True:
        state ^= (state << 13) & 0xFFFFFFFF
        state ^= (state >> 17) & 0xFFFFFFFF
        state ^= (state << 5) & 0xFFFFFFFF
        state &= 0xFFFFFFFF
        yield state / 0x100000000

def mersenne_twister(seed : int):
    rng = random.Random(seed)
    while True:
        yield rng.random()

# ------------------ Simulation Functions ------------------

def arrival_rate(t):
    return 20 + 15 * sin((2 * pi * (t - 6)) / 24)

def generate_arrival_times(random_generator, T = 48, lamda_max = 35):
    events = []
    U = next(random_generator)
    t =-log(U) / lamda_max
    while t <= T:
        V = next(random_generator)
        if V < arrival_rate(t) / lamda_max:
            events.append(t)
        t +=-log(next(random_generator)) / lamda_max
    return events

def generate_service_times(random_generator, n, mu = 35):
    service_times = [0] * n 
    for i in range(n):
        U = next(random_generator)
        service_times[i] = -log(U) / mu
    return service_times

def simulate_queue(arrival_times, service_times):
    n = len(arrival_times)
    start_time = [0] * n
    end_time = [0] * n
    start_time[0] = arrival_times[0]
    end_time[0] = start_time[0] + service_times[0]
    for i in range(1,n):
        start_time[i] = max(arrival_times[i], end_time[i-1])
        end_time[i] = start_time[i] + service_times[i]
    return arrival_times, start_time, end_time, service_times

# ------------------ Metrics ------------------

def compute_hourly_utilization(arrival_times, start_time, end_time):
    server_utilization_rate = [0] * 48
    length = len(arrival_times)
    for i in range(length):
        usage_start = start_time[i]
        usage_end = end_time[i]
        
        for j in range(48) : 
            hour_start = j       
            hour_end = j + 1     

            overlap_start = max(hour_start, usage_start)
            overlap_end = min(hour_end, usage_end)
            overlap = max(0, overlap_end - overlap_start)
            
            server_utilization_rate[j] += overlap
    return server_utilization_rate

def compute_avg_time_in_system(end_time, arrival_times):
    avg_customer_time = 0
    length = len(arrival_times)
    for i in range(length):
        avg_customer_time += end_time[i] - arrival_times[i]
    avg_customer_time /= length
    return avg_customer_time

def compute_waiting_times(start_time, arrival_times):
    n = len(start_time)
    waiting_time_distribution = [0] * n

    for i in range(n):
        arrival = arrival_times[i]
        attended = start_time[i]

        waiting_time_distribution[i] = attended - arrival
    
    return waiting_time_distribution

def compute_utilization_percentage(service_times):
    total_time = sum(service_times)
    avg_time = (total_time / 48) * 100
    return avg_time

def compute_queue_lengths_at_arrival(arrival_times, start_time,end_time):
    n = len(arrival_times)
    queue_length = [0] * n
    for i in range(n):
        count = 0
        if arrival_times[i] != start_time[i]:
            for j in range(n):
                if i != j and arrival_times[j] <= arrival_times[i] and  end_time[j] > arrival_times[i]:
                    count += 1
        queue_length[i] = count
    return queue_length

def compute_total_times_in_system(end_time, arrival_times):
    n = len(end_time)
    waiting_time_distribution = [0] * n

    for i in range(n):
        arrival = arrival_times[i]
        leave = end_time[i]

        waiting_time_distribution[i] = leave - arrival
    return waiting_time_distribution

def compute_interarrival_times(arrival_times):
    length = len(arrival_times)
    interarrival_times = []
    for i in range(1, length):
        interarrival_times.append(arrival_times[i] - arrival_times[i - 1])
    return interarrival_times

# ------------------ Plotting Functions ------------------

def plot_line(data, title, xlabel, ylabel):
    plt.figure(figsize=(10, 5))
    plt.plot(range(len(data)), data, marker='o')
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.grid(True)
    plt.tight_layout()
    plt.show()

def plot_histogram(data, title, xlabel, ylabel, bins=30):
    plt.figure(figsize=(10, 5))
    plt.hist(data, bins=bins, alpha=0.75, edgecolor='black')
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.grid(True)
    plt.tight_layout()
    plt.show()

def plot_queue_lengths(lengths, generator_name):
    plt.figure(figsize=(10, 5))
    plt.step(range(len(lengths)), lengths, where='mid')
    plt.title(f"Queue length upon arrival - {generator_name}")
    plt.xlabel("Customer index")
    plt.ylabel("Waiting customers")
    plt.grid(True)
    plt.tight_layout()
    plt.show()

def plot_combined_histogram(data1, data2, label1, label2, title, xlabel, ylabel):
    plt.figure(figsize=(10, 5))
    plt.hist(data1, bins=30, alpha=0.6, label=label1, edgecolor='black')
    plt.hist(data2, bins=30, alpha=0.6, label=label2, edgecolor='black')
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()

# ------------------ Analysis ------------------

def analyze(generator_name, arrivals, start_times, end_times, service_times):
    utilization = compute_hourly_utilization(arrival_times = arrivals, start_time=start_times, end_time=end_times)
    plot_line(utilization, f"Server hourly utilization - {generator_name}", "Hour", "Occupied time (h)")

    avg_time_in_system = sum(compute_total_times_in_system(arrival_times= arrivals, end_time=end_times)) / len(arrivals)
    print(f"[{generator_name}] Average time in system: {avg_time_in_system:.2f} h")

    waiting_times = compute_waiting_times( start_time=start_times, arrival_times= arrivals)
    plot_histogram(waiting_times, f"Waiting times - {generator_name}", "Waiting time (h)", "Customers")

    utilization_pct = compute_utilization_percentage(service_times)
    print(f"[{generator_name}] Server utilization percentage: {utilization_pct:.2f}%")

    queue_lengths = compute_queue_lengths_at_arrival(arrival_times= arrivals, start_time=start_times, end_time=end_times)
    plot_queue_lengths(queue_lengths, generator_name)

    times_in_system = compute_total_times_in_system(arrival_times= arrivals, end_time=end_times)
    plot_histogram(times_in_system, f"Time in system - {generator_name}", "Duration (h)", "Customers")

    interarrivals = compute_interarrival_times(arrival_times= arrivals)
    plot_combined_histogram(interarrivals, service_times, "Inter-arrivals", "Service duration", f"Arrivals vs Service - {generator_name}", "Time (h)", "Frequency")

# ------------------ Main ------------------

def main():
    seed = 1
    generators = [("LCG", lcg), ("XORShift", xorshift), ("Mersenne Twister", mersenne_twister)]
    for name, gen_func in generators:
        rng = gen_func(seed)
        arrivals = generate_arrival_times(rng)
        services = generate_service_times(rng, len(arrivals))
        arrivals, starts, ends, services = simulate_queue(arrival_times=arrivals, service_times=services)
        analyze(generator_name= name, arrivals=arrivals, start_times=starts, end_times=ends, service_times=services)

main()