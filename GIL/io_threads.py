import time           # For measuring execution time
import threading      # For using threads

# Function to simulate I/O work (sleep for 1 second)
def io_work():
    time.sleep(1)

start = time.perf_counter()  # Start timer

threads = []
for _ in range(4):  # Create 4 threads
    t = threading.Thread(target=io_work)  # Each thread runs io_work()
    threads.append(t)
    t.start()  # Start the thread

for t in threads:
    t.join()   # Wait for all threads to finish

end = time.perf_counter()    # End timer
print("I/O threads (4 threads):", end - start)  # Print total time taken

# Note:
# While sleeping/waiting, threads can overlap.
# So threads help a lot for I/O tasks.