import threading
import time
import random

class Monitor:
    def __init__(self):
        self.readers = 0
        self.writing = False
        self.lock = threading.Condition()

    def start_read(self):
        with self.lock:
            while self.writing:
                self.lock.wait()
            self.readers += 1

    def end_read(self):
        with self.lock:
            self.readers -= 1
            if self.readers == 0:
                self.lock.notify_all()

    def start_write(self):
        with self.lock:
            while self.writing or self.readers > 0:
                self.lock.wait()
            self.writing = True

    def end_write(self):
        with self.lock:
            self.writing = False
            self.lock.notify_all()

m = Monitor()

def reader(id):
    while True:
        m.start_read()
        print(f"Reader {id} is reading")
        time.sleep(0.3)
        m.end_read()
        time.sleep(random.random())

def writer(id):
    while True:
        m.start_write()
        print(f"Writer {id} is writing")
        time.sleep(0.5)
        m.end_write()
        time.sleep(random.random())

for i in range(3):
    threading.Thread(target=reader, args=(i+1,)).start()

for i in range(2):
    threading.Thread(target=writer, args=(i+1,)).start()
