n = int(input("Enter number of processes: "))

processes = []
for i in range(n):
    pid = f"P{i+1}"
    bt = int(input(f"Enter Burst Time for {pid}: "))
    pr = int(input(f"Enter Priority for {pid} (lower = higher priority): "))
    processes.append([pid, bt, pr])

processes.sort(key=lambda x: x[2])

waiting_time = [0] * n
turnaround_time = [0] * n

for i in range(1, n):
    waiting_time[i] = waiting_time[i-1] + processes[i-1][1]

for i in range(n):
    turnaround_time[i] = waiting_time[i] + processes[i][1]

print("\n--- Priority Scheduling Result ---")
print("Process\tBT\tPR\tWT\tTAT")
for i in range(n):
    print(f"{processes[i][0]}\t{processes[i][1]}\t{processes[i][2]}\t{waiting_time[i]}\t{turnaround_time[i]}")

avg_wt = sum(waiting_time)/n
avg_tat = sum(turnaround_time)/n

print(f"\nAverage Waiting Time: {avg_wt:.2f}")
print(f"Average Turnaround Time: {avg_tat:.2f}")
