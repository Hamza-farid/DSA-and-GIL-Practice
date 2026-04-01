import time

def io_work():
    time.sleep(1)  # pretend we are waiting for network/disk

start = time.perf_counter()
io_work()
io_work()
io_work()
io_work()
end = time.perf_counter()

print("I/O single (4 waits):", end - start)