import logging
import threading
import time
import random

# Setup logging for clear output
LOG_FORMAT = '%(asctime)s %(threadName)-17s %(levelname)-8s %(message)s'
logging.basicConfig(level=logging.INFO, format=LOG_FORMAT)

# Shared resources
semaphore = threading.Semaphore(0)
number = None  # shared number between producer and consumer


def producer(count):
    """Produces random numbers and releases the semaphore each time."""
    global number
    for i in range(count):
        time.sleep(random.uniform(1, 2))  # simulate work
        number = random.randint(1, 100)
        logging.info(f'Producer generated number: {number}')
        semaphore.release()  # Signal the consumer that data is ready


def consumer(count, out_list):
    """Waits for the semaphore and consumes the number (computes its cube)."""
    total_sum = 0
    for i in range(count):
        logging.info('Consumer waiting for number...')
        semaphore.acquire()  # Wait until producer releases
        cube = number ** 3
        total_sum += cube
        logging.info(f'Consumer processed number: {number}, cube: {cube}, total so far: {total_sum}')
    out_list.append(total_sum)


def do_something(count, out_list):
    """Starts producer and consumer threads using a semaphore."""
    t1 = threading.Thread(target=producer, args=(count,), name="Producer")
    t2 = threading.Thread(target=consumer, args=(count, out_list), name="Consumer")

    t1.start()
    t2.start()

    t1.join()
    t2.join()


if __name__ == "__main__":
    results = []
    do_something(5, results)
    logging.info(f"Final total sum of cubes computed by consumer: {results[0]}")
