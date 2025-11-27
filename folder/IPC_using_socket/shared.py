from multiprocessing import Process, shared_memory
import time

def writer(shm_name):
    shm = shared_memory.SharedMemory(name=shm_name)
    shm.buf[:5] = b'Hello'
    shm.close()

def reader(shm_name):
    shm = shared_memory.SharedMemory(name=shm_name)
    print("Reader reads:", bytes(shm.buf[:5]))
    shm.close()

shm = shared_memory.SharedMemory(create=True, size=10)
p1 = Process(target=writer, args=(shm.name,))
p2 = Process(target=reader, args=(shm.name,))

p1.start()
p1.join()
p2.start()
p2.join()

shm.close()
shm.unlink()
