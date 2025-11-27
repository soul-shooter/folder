import threading
import time
import random

read_count = 0
read_count_lock = threading.Lock()
resource_lock = threading.Lock()

def reader(id):
    global read_count
    while True:
        with read_count_lock:
            read_count += 1
            if read_count == 1:
                resource_lock.acquire()
        print(f"Reader {id} is reading")
        time.sleep(0.3)
        with read_count_lock:
            read_count -= 1
            if read_count == 0:
                resource_lock.release()
        time.sleep(random.random())

def writer(id):
    while True:
        resource_lock.acquire()
        print(f"Writer {id} is writing")
        time.sleep(0.5)
        resource_lock.release()
        time.sleep(random.random())

threads = []
for i in range(3):
    t = threading.Thread(target=reader, args=(i+1,))
    threads.append(t)
    t.start()

for i in range(2):
    t = threading.Thread(target=writer, args=(i+1,))
    threads.append(t)
    t.start()

for t in threads:
    t.join()
