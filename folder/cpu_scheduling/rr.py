n = int(input("Enter number of processes: "))
quantum = int(input("Enter Time Quantum: "))

processes = []
bt = []
for i in range(n):
    pid = f"P{i+1}"
    b = int(input(f"Enter Burst Time for {pid}: "))
    processes.append(pid)
    bt.append(b)

rem_bt = bt.copy()
waiting_time = [0] * n
time = 0

while True:
    done = True
    for i in range(n):
        if rem_bt[i] > 0:
            done = False
            if rem_bt[i] > quantum:
                time += quantum
                rem_bt[i] -= quantum
            else:
                time += rem_bt[i]
                waiting_time[i] = time - bt[i]
                rem_bt[i] = 0
    if done:
        break

turnaround_time = [waiting_time[i] + bt[i] for i in range(n)]

print("\n--- Round Robin Scheduling Result ---")
print("Process\tBT\tWT\tTAT")
for i in range(n):
    print(f"{processes[i]}\t{bt[i]}\t{waiting_time[i]}\t{turnaround_time[i]}")

avg_wt = sum(waiting_time)/n
avg_tat = sum(turnaround_time)/n

print(f"\nAverage Waiting Time: {avg_wt:.2f}")
print(f"Average Turnaround Time: {avg_tat:.2f}")
