import time
import multiprocessing as mp

def cpu_work(n):
    total = 0
    for i in range(n):
        total += i * i
    return total

if __name__ == "__main__":
    n = 8_000_000

    start = time.perf_counter()

    with mp.Pool(4) as pool:
        pool.map(cpu_work, [n, n, n, n])

    end = time.perf_counter()
    print("CPU processes (4 processes):", end - start)

# Note:
# Each process has its OWN Python interpreter + its OWN GIL.
# That’s why CPU work can speed up with processes.