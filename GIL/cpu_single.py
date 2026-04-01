import time  # Import time module for measuring execution time

# Function to do CPU-heavy work (sum of squares)
def cpu_work(n):
    total = 0
    for i in range(n):      # Loop from 0 to n-1
        total += i * i      # Add square of i to total
    return total            # Return the result

n = 8_000_000  # Number of iterations for each run

start = time.perf_counter()  # Start timer

cpu_work(n)  # First run
cpu_work(n)  # Second run
cpu_work(n)  # Third run
cpu_work(n)  # Fourth run

end = time.perf_counter()    # End timer

print("CPU single (4 runs):", end - start)  # Print total time taken for 4 runs