from threading import Thread
from queue import Queue
import random
import time


class Producer(Thread):
    """Produces random numbers and adds them to a queue."""

    def __init__(self, queue, count):
        super().__init__(name="Producer")
        self.queue = queue
        self.count = count

    def run(self):
        for _ in range(self.count):
            num = random.randint(1, 100)
            self.queue.put(num)  # put item into the queue
            print(f"{self.name}: produced number {num}")
            time.sleep(1)  # simulate work


class Consumer(Thread):
    """Consumes numbers from the queue and computes the sum of their cubes."""

    def __init__(self, queue, count, out_list):
        super().__init__(name="Consumer")
        self.queue = queue
        self.count = count
        self.out_list = out_list
        self.total_sum = 0

    def run(self):
        for _ in range(self.count):
            num = self.queue.get()  # take item from queue
            cube = num ** 3
            self.total_sum += cube
            print(f"{self.name}: consumed number {num}, cube = {cube}, total so far = {self.total_sum}")
            self.queue.task_done()  # mark task as done
            time.sleep(0.5)
        self.out_list.append(self.total_sum)


def do_something(count, out_list):
    """Main function that starts producer and consumer threads using a Queue."""
    q = Queue()

    producer = Producer(q, count)
    consumer = Consumer(q, count, out_list)

    producer.start()
    consumer.start()

    producer.join()
    consumer.join()


if __name__ == "__main__":
    results = []
    do_something(5, results)
    print(f"\nFinal sum of cubes computed by consumer: {results[0]}")
