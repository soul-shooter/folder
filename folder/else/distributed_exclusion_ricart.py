import threading
import time
import random

class ProcessME:
    def __init__(self, pid, processes):
        self.pid = pid
        self.clock = 0
        self.queue = []
        self.processes = processes

    def request_cs(self):
        self.clock += 1
        print(f"P{self.pid} requests CS at time {self.clock}")
        for p in self.processes:
            if p.pid != self.pid:
                p.receive_request(self.pid, self.clock)
        while any(self.queue):
            time.sleep(0.1)
        print(f"P{self.pid} enters CS")
        time.sleep(random.uniform(0.5, 1.0))
        print(f"P{self.pid} exits CS")

    def receive_request(self, pid, t):
        self.clock = max(self.clock, t) + 1
        print(f"P{self.pid} received CS request from P{pid} at time {self.clock}")
        self.queue.append(pid)
        time.sleep(0.1)
        self.queue.remove(pid)

def simulate_me():
    processes = []
    for i in range(3):
        processes.append(ProcessME(i+1, []))
    for p in processes:
        p.processes = processes

    threads = []
    for p in processes:
        t = threading.Thread(target=p.request_cs)
        threads.append(t)
        t.start()
        time.sleep(0.3)

    for t in threads:
        t.join()

simulate_me()
