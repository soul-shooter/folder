import threading

counter = 0
lock = threading.Lock()

def run():
    global counter
    with lock:
        counter += 1
        print("Counter:", counter)

t1 = threading.Thread(target=run)
t2 = threading.Thread(target=run)

t1.start()
t2.start()

t1.join()
t2.join()
