import time

# 1. sleep: pause the program for N seconds (fractions are fine)
for second in range(3, 0, -1):
    print(second)
    time.sleep(1)
print("Go!")

# 2. time(): the current Unix timestamp, seconds since 1970-01-01 00:00 UTC
print(time.time())  # e.g. 1743844023.512

# 3. perf_counter: a stopwatch for measuring how long code takes.
#    Use time() for "when", perf_counter() for "how long": the system clock
#    can be adjusted while your code runs, the stopwatch can't.
start = time.perf_counter()
total = sum(range(10_000_000))
elapsed = time.perf_counter() - start
print(f"sum() of 10 million numbers took {elapsed:.3f} s")

# 4. sleep in real life: retry a busy service, waiting a bit longer each time
for attempt in range(1, 4):
    pause = attempt * 0.5
    print(f"Attempt {attempt}: service busy, retrying in {pause} s")
    time.sleep(pause)
print("Giving up after 3 attempts")
