import random
import threading
import time
import logging

# Configure logging to show which thread is doing what
LOG_FORMAT = '%(asctime)s %(threadName)-17s %(levelname)-8s %(message)s'
logging.basicConfig(level=logging.INFO, format=LOG_FORMAT)

# Shared data
numbers = []           # List to hold produced random numbers
condition = threading.Condition()
MAX_ITEMS = 5          # Maximum size of the shared list


class Producer(threading.Thread):
    """Produces random numbers and adds them to the shared list."""

    def produce(self):
        with condition:
            # Wait if the buffer is full
            if len(numbers) == MAX_ITEMS:
                logging.info("Buffer full — producer waiting")
                condition.wait()

            num = random.randint(1, 100)
            numbers.append(num)
            logging.info(f"Produced number: {num} (Total items: {len(numbers)})")

            # Notify the consumer that an item is available
            condition.notify()

    def run(self):
        for _ in range(10):   # produce 10 numbers
            time.sleep(random.uniform(0.5, 1.5))
            self.produce()


class Consumer(threading.Thread):
    """Consumes numbers from the shared list and computes the sum of their cubes."""

    def __init__(self):
        super().__init__()
        self.total_sum = 0  # stores sum of cubes

    def consume(self):
        with condition:
            # Wait if there are no numbers to consume
            if not numbers:
                logging.info("No items to consume — consumer waiting")
                condition.wait()

            num = numbers.pop(0)
            cube = num ** 3
            self.total_sum += cube
            logging.info(f"Consumed number: {num}, cube: {cube}, total sum so far: {self.total_sum}")

            # Notify the producer that there’s space available
            condition.notify()

    def run(self):
        for _ in range(10):   # consume 10 numbers
            time.sleep(random.uniform(1, 2))
            self.consume()


def main():
    logging.info("Starting Producer and Consumer threads...")

    producer = Producer(name="Producer")
    consumer = Consumer()
    consumer.name = "Consumer"

    producer.start()
    consumer.start()

    producer.join()
    consumer.join()

    logging.info(f"Final total sum of cubes computed by consumer: {consumer.total_sum}")


if __name__ == "__main__":
    main()
