def is_safe(processes, avail, max_need, alloc, n, m):
    finish = [0] * n
    safe_seq = []
    work = avail[:]

    while len(safe_seq) < n:
        found = False
        for i in range(n):
            if finish[i] == 0:
                need = [max_need[i][j] - alloc[i][j] for j in range(m)]
                if all(need[j] <= work[j] for j in range(m)):
                    work = [work[j] + alloc[i][j] for j in range(m)]
                    safe_seq.append(i)
                    finish[i] = 1
                    found = True
        if not found:
            return False, []
    return True, safe_seq

n = int(input("Enter number of processes: "))
m = int(input("Enter number of resources: "))

max_need = []
alloc = []
avail = list(map(int, input("Enter available resources: ").split()))

for i in range(n):
    max_need.append(list(map(int, input(f"Enter Max for P{i}: ").split())))
    alloc.append(list(map(int, input(f"Enter Alloc for P{i}: ").split())))

safe, seq = is_safe(list(range(n)), avail, max_need, alloc, n, m)

if safe:
    print("System is in SAFE state")
    print("Safe sequence:", " -> ".join(f"P{x}" for x in seq))
else:
    print("System is in UNSAFE state (Deadlock Possible)")
