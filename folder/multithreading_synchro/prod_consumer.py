import threading
import time
import random

buffer = []
buffer_size = 5

empty = threading.Semaphore(buffer_size)
full = threading.Semaphore(0)
lock = threading.Lock()

def producer(id):
    while True:
        item = random.randint(1, 100)
        empty.acquire()
        with lock:
            buffer.append(item)
            print(f"Producer {id} produced {item}")
        full.release()
        time.sleep(random.random())

def consumer(id):
    while True:
        full.acquire()
        with lock:
            item = buffer.pop(0)
            print(f"Consumer {id} consumed {item}")
        empty.release()
        time.sleep(random.random())

threads = []

for i in range(2):
    t = threading.Thread(target=producer, args=(i+1,))
    threads.append(t)
    t.start()

for i in range(2):
    t = threading.Thread(target=consumer, args=(i+1,))
    threads.append(t)
    t.start()

for t in threads:
    t.join()
