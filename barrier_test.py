import random
from threading import Barrier, Thread
from time import ctime, sleep

# Number of threads (simulating multiple workers doing the math task)
num_threads = 3
barrier = Barrier(num_threads)  # All threads must reach this point before continuing

def do_something(count, out_list, thread_name):
    """Generates random numbers and computes the sum of their cubes."""
    total = 0
    for _ in range(count):
        num = random.randint(1, 100)
        total += num ** 3
        sleep(0.2)  # small delay to simulate work
    out_list.append((thread_name, total))
    print(f"{thread_name} reached the barrier at: {ctime()}")
    
    # Wait for other threads to finish
    barrier.wait()
    print(f"{thread_name} passed the barrier at: {ctime()}")

def main():
    threads = []
    results = []

    print("Starting computation tasks...\n")

    for i in range(num_threads):
        t = Thread(target=do_something, args=(5, results, f"Worker-{i+1}"))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    print("\nAll threads have passed the barrier!")
    print("Results collected:")
    for name, total in results:
        print(f"{name}: Sum of cubes = {total}")

if __name__ == "__main__":
    main()
