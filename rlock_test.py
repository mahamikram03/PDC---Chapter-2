import threading
import random
import time


class CubeCalculator:
    """Class that safely computes the sum of cubes using RLock."""
    def __init__(self):
        self.lock = threading.RLock()
        self.total_sum = 0

    def add_cube(self, num):
        """Compute cube and add it to the total sum."""
        with self.lock:
            cube = num ** 3
            self.total_sum += cube
            print(f"Added cube of {num} = {cube}. Total sum so far: {self.total_sum}")

    def generate_and_add(self, count):
        """Generate random numbers and add their cubes to the total sum."""
        with self.lock:
            for _ in range(count):
                num = random.randint(1, 100)
                self.add_cube(num)
                time.sleep(0.5)


def worker(calc_obj, count):
    """Thread worker to perform cube computation."""
    print(f"Thread {threading.current_thread().name} starting with count={count}")
    calc_obj.generate_and_add(count)
    print(f"Thread {threading.current_thread().name} finished.")


def do_something(count, out_list):
    """Main function that starts threads and uses RLock for safe updates."""
    calculator = CubeCalculator()

    # Two threads both modifying the same CubeCalculator safely
    t1 = threading.Thread(target=worker, args=(calculator, count), name="Worker-1")
    t2 = threading.Thread(target=worker, args=(calculator, count), name="Worker-2")

    t1.start()
    t2.start()

    t1.join()
    t2.join()

    out_list.append(calculator.total_sum)


if __name__ == "__main__":
    results = []
    do_something(5, results)
    print(f"\nFinal total sum of cubes: {results[0]}")
