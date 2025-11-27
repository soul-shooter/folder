import threading
import time
import random

class Process:
    def __init__(self, pid):
        self.pid = pid
        self.clock = 0

    def send_event(self, other):
        self.clock += 1
        print(f"P{self.pid} sends message at time {self.clock} to P{other.pid}")
        other.receive_event(self.clock)

    def receive_event(self, t):
        self.clock = max(self.clock, t) + 1
        print(f"P{self.pid} received message, updated clock to {self.clock}")

def simulate():
    p1 = Process(1)
    p2 = Process(2)
    p3 = Process(3)

    p1.send_event(p2)
    time.sleep(0.5)
    p2.send_event(p3)
    time.sleep(0.5)
    p3.send_event(p1)

simulate()
