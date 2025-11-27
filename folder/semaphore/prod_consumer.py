import threading
import time
import random

buffer = []
size = 5

empty = threading.Semaphore(size)
full = threading.Semaphore(0)
mutex = threading.Semaphore(1)

def producer(id):
    while True:
        item = random.randint(1, 100)
        empty.acquire()
        mutex.acquire()
        buffer.append(item)
        print(f"Producer {id} produced {item}")
        mutex.release()
        full.release()
        time.sleep(random.random())

def consumer(id):
    while True:
        full.acquire()
        mutex.acquire()
        item = buffer.pop(0)
        print(f"Consumer {id} consumed {item}")
        mutex.release()
        empty.release()
        time.sleep(random.random())

for i in range(2):
    threading.Thread(target=producer, args=(i+1,)).start()

for i in range(2):
    threading.Thread(target=consumer, args=(i+1,)).start()
