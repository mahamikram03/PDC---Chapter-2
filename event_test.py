import logging
import threading
import time
import random

# Configure logging for thread visibility
LOG_FORMAT = '%(asctime)s %(threadName)-17s %(levelname)-8s %(message)s'
logging.basicConfig(level=logging.INFO, format=LOG_FORMAT)

# Shared data
numbers = []  # shared list between producer and consumer
event = threading.Event()


class Producer(threading.Thread):
    """Produces random numbers and notifies the consumer using Event."""
    def __init__(self, count):
        super().__init__(name="Producer")
        self.count = count

    def run(self):
        for _ in range(self.count):
            time.sleep(random.uniform(1, 2))
            num = random.randint(1, 100)
            numbers.append(num)
            logging.info(f"Produced number: {num}")
            event.set()      # Notify the consumer that a new number is ready
            event.clear()    # Reset the event


class Consumer(threading.Thread):
    """Consumes numbers when signaled by the Event and computes sum of cubes."""
    def __init__(self, count, out_list):
        super().__init__(name="Consumer")
        self.count = count
        self.out_list = out_list
        self.total_sum = 0

    def run(self):
        for _ in range(self.count):
            event.wait()   # Wait for producer signal
            if numbers:
                num = numbers.pop(0)
                cube = num ** 3
                self.total_sum += cube
                logging.info(f"Consumed number: {num}, cube: {cube}, total sum so far: {self.total_sum}")
            else:
                logging.info("No numbers available to consume.")
            event.clear()
        self.out_list.append(self.total_sum)


def do_something(count, out_list):
    """Spawns a producer and consumer thread using Event signaling."""
    producer = Producer(count)
    consumer = Consumer(count, out_list)

    producer.start()
    consumer.start()

    producer.join()
    consumer.join()


if __name__ == "__main__":
    results = []
    do_something(5, results)
    logging.info(f"Final sum of cubes computed by consumer: {results[0]}")
