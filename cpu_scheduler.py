# CPU Scheduling Algorithm Simulator (FCFS & SJF)

def calculate_fcfs(processes):
    print("\n--- First-Come, First-Served (FCFS) Scheduling ---")
    n = len(processes)
    waiting_time = [0] * n
    turnaround_time = [0] * n

    # Calculate Waiting Time
    for i in range(1, n):
        waiting_time[i] = waiting_time[i - 1] + processes[i - 1][1]

    # Calculate Turnaround Time
    for i in range(n):
        turnaround_time[i] = waiting_time[i] + processes[i][1]

    # Display Table
    print(f"{'Process':<10}{'Burst Time':<15}{'Waiting Time':<15}{'Turnaround Time':<15}")
    total_wt = 0
    total_tat = 0
    for i in range(n):
        print(f"{processes[i][0]:<10}{processes[i][1]:<15}{waiting_time[i]:<15}{turnaround_time[i]:<15}")
        total_wt += waiting_time[i]
        total_tat += turnaround_time[i]

    print(f"\nAverage Waiting Time: {total_wt / n:.2f}")
    print(f"Average Turnaround Time: {total_tat / n:.2f}")

def calculate_sjf(processes):
    print("\n--- Shortest Job First (SJF) Scheduling ---")
    # Sort processes by Burst Time (ascending order)
    sorted_procs = sorted(processes, key=lambda x: x[1])
    n = len(sorted_procs)
    waiting_time = [0] * n
    turnaround_time = [0] * n

    for i in range(1, n):
        waiting_time[i] = waiting_time[i - 1] + sorted_procs[i - 1][1]

    for i in range(n):
        turnaround_time[i] = waiting_time[i] + sorted_procs[i][1]

    print(f"{'Process':<10}{'Burst Time':<15}{'Waiting Time':<15}{'Turnaround Time':<15}")
    total_wt = 0
    total_tat = 0
    for i in range(n):
        print(f"{sorted_procs[i][0]:<10}{sorted_procs[i][1]:<15}{waiting_time[i]:<15}{turnaround_time[i]:<15}")
        total_wt += waiting_time[i]
        total_tat += turnaround_time[i]

    print(f"\nAverage Waiting Time: {total_wt / n:.2f}")
    print(f"Average Turnaround Time: {total_tat / n:.2f}")

# Main Program
print("=== Operating System CPU Scheduling Simulator ===")
num = int(input("Enter number of processes: "))
process_list = []

for i in range(num):
    bt = int(input(f"Enter Burst Time for P{i+1}: "))
    process_list.append((f"P{i+1}", bt))

calculate_fcfs(process_list)
calculate_sjf(process_list)