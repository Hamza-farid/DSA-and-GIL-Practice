import time           # For measuring execution time
import threading      # For using threads

# Function to do CPU-heavy work (sum of squares)
def cpu_work(n):
    total = 0
    for i in range(n):      # Loop from 0 to n-1
        total += i * i      # Add square of i to total
    return total

# Worker function for each thread
def worker(n):
    cpu_work(n)

n = 8_000_000  # Number of iterations for each thread

start = time.perf_counter()  # Start timer

threads = []
for _ in range(4):  # Create 4 threads
    t = threading.Thread(target=worker, args=(n,))  # Each thread runs worker(n)
    threads.append(t)
    t.start()  # Start the thread

for t in threads:
    t.join()   # Wait for all threads to finish

end = time.perf_counter()    # End timer
print("CPU threads (4 threads):", end - start)  # Print total time taken

# Note:
# In CPython, GIL allows only ONE thread to run Python code at a time.
# So CPU-heavy Python code often doesn't speed up with threads.