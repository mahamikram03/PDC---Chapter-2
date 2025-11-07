import threading
import time
import os
import random
from threading import Thread
from random import randint

# Lock Definition
threadLock = threading.Lock()
out_list = []  # Shared list

class MyThreadClass(Thread):
    def __init__(self, name, count, duration):
        Thread.__init__(self)
        self.name = name
        self.count = count
        self.duration = duration

    def run(self):
        # Acquire the Lock
        threadLock.acquire()
        print("---> " + self.name +
              " running, belonging to process ID " +
              str(os.getpid()) + "\n")

        # Perform the math task
        do_something(self.count, out_list)

        # Sleep while holding the lock
        time.sleep(self.duration)

        print("---> " + self.name + " over\n")

        # Release the Lock
        threadLock.release()


def do_something(count, out_list):
    """Generates random numbers and computes the sum of their cubes."""
    total = 0
    for _ in range(count):
        num = random.randint(1, 100)
        total += num ** 3
    out_list.append(total)


def main():
    start_time = time.time()

    # Thread Creation 
    thread1 = MyThreadClass("Thread#1 ", randint(1, 5), randint(1, 3))
    thread2 = MyThreadClass("Thread#2 ", randint(1, 5), randint(1, 3))
    thread3 = MyThreadClass("Thread#3 ", randint(1, 5), randint(1, 3))
    thread4 = MyThreadClass("Thread#4 ", randint(1, 5), randint(1, 3))
    thread5 = MyThreadClass("Thread#5 ", randint(1, 5), randint(1, 3))

    # Thread Running
    thread1.start()
    thread2.start()
    thread3.start()
    thread4.start()
    thread5.start()

    # Thread Joining
    thread1.join()
    thread2.join()
    thread3.join()
    thread4.join()
    thread5.join()

    # End
    print("End")
    print("All results:", out_list)

    # Execution Time
    print("--- %s seconds ---" % (time.time() - start_time))


if __name__ == "__main__":
    main()
