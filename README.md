Parallel and Distributed Computing – Chapter 2
Thread Synchronization in Python

Prepared by: Maham
Course: Parallel and Distributed Computing (PDC)
Chapter 2

Objective:
The objective of this chapter is to understand thread synchronization using different primitives provided by Python’s threading and queue modules. Each example demonstrates how multiple threads can cooperate safely while sharing resources, avoiding race conditions and deadlocks.

Tools & Technologies:
- Language: Python 3
- Modules Used: threading, queue, random, time
- IDE: Visual Studio Code

Folder Structure:
PDC-Chapter2/
│
├── barrier_test.py
├── condition_test.py
├── event_test.py
├── lock_test.py
├── math_test.py
├── queue_test.py
├── rlock_test.py
├── semaphore_test.py
└── README.md

------------------------------------------------------------
1. barrier_test.py
Objective:
To demonstrate how the Barrier synchronization primitive allows multiple threads to wait for each other before continuing.

Theory:
A Barrier ensures that all participating threads reach a common point before any of them proceeds further. It’s useful for coordinating phases in parallel tasks.

Code Explanation:
- A Barrier object is created with a set number of threads.
- Each thread performs some task and then waits at the barrier.
- When all threads reach the barrier, they are released together.

Expected Output:
Threads print a message as they reach the barrier, and once all arrive, they continue together.

Conclusion:
The Barrier helps synchronize thread execution at a common point, ensuring no thread proceeds prematurely.

------------------------------------------------------------
2. condition_test.py
Objective:
To demonstrate producer-consumer synchronization using Condition objects.

Theory:
A Condition allows threads to wait for specific conditions to be met. The producer thread notifies the consumer when a resource becomes available.

Code Explanation:
- A shared list is used as a buffer.
- The producer adds data and notifies the consumer.
- The consumer waits until notified and then processes the data.

Expected Output:
Producer prints messages when producing; consumer prints messages after being notified.

Conclusion:
The Condition object enables fine-grained thread coordination through wait-notify signaling.

------------------------------------------------------------
3. event_test.py
Objective:
To demonstrate thread communication using an Event signal.

Theory:
An Event is a simple flag that threads can set, clear, and wait for. It allows one thread to signal another when a certain condition is met.

Code Explanation:
- The main thread clears the event initially.
- The producer sets the event when data is ready.
- The consumer waits until the event is set before proceeding.

Expected Output:
Consumer remains idle until producer sets the event, then processes data.

Conclusion:
Event objects provide a simple and efficient way to signal threads to start or resume work.

------------------------------------------------------------
4. lock_test.py
Objective:
To prevent race conditions using a Lock.

Theory:
A Lock ensures that only one thread accesses a shared resource at a time. It prevents data corruption and inconsistent states.

Code Explanation:
- A lock is acquired before modifying a shared variable and released afterward.
- Threads use time.sleep() between acquire() and release() to simulate delay.

Expected Output:
Each thread updates shared data safely, without overlapping operations.

Conclusion:
Locks enforce mutual exclusion, ensuring that critical sections execute atomically.

------------------------------------------------------------
5. math_test.py
Objective:
To perform a mathematical operation (sum of cubes) in a thread-safe manner.

Theory:
When multiple threads perform computations that modify shared lists or totals, synchronization ensures data consistency.

Code Explanation:
- The function do_something(count, out_list) generates random numbers and sums their cubes.
- A Lock can be added to protect shared access to out_list.

Expected Output:
Displays the cumulative sum of cubes without data corruption.

Conclusion:
Proper synchronization during computations ensures consistent and accurate results in multi-threaded programs.

------------------------------------------------------------
6. queue_test.py
Objective:
To implement producer-consumer communication using queue.Queue.

Theory:
A Queue is thread-safe by design, allowing multiple producers and consumers to communicate safely without explicit locks.

Code Explanation:
- Producers add random data to the queue.
- Consumers remove and process items concurrently.

Expected Output:
Smooth producer-consumer interaction without deadlocks or race conditions.

Conclusion:
queue.Queue provides a built-in, efficient, and safe synchronization mechanism.

------------------------------------------------------------
7. rlock_test.py
Objective:
To demonstrate Reentrant Locks (RLock), allowing a thread to acquire the same lock multiple times.

Theory:
An RLock is useful when the same thread calls functions that each acquire the same lock, avoiding self-deadlocks.

Code Explanation:
- The program uses a shared lock (RLock) to protect total updates.
- Sleep is used between acquire() and release() to simulate realistic delay.

Expected Output:
Threads execute safely even when a lock is re-acquired within nested calls.

Conclusion:
RLock enables safe reentrancy, preventing deadlocks in nested locking scenarios.

------------------------------------------------------------
8. semaphore_test.py
Objective:
To control access to limited resources using a Semaphore.

Theory:
A Semaphore maintains a counter that limits how many threads can access a shared resource at once.

Code Explanation:
- A Semaphore is initialized with a maximum access count.
- Each thread acquires the semaphore before entering the critical section and releases it after completion.

Expected Output:
Limited number of threads enter the critical section concurrently.

Conclusion:
Semaphores are ideal for managing resource pools or controlling concurrency limits.

------------------------------------------------------------
Overall Conclusion:
This collection of programs demonstrates various thread synchronization techniques in Python. Each synchronization primitive provides different levels of control and communication between threads, helping prevent race conditions, deadlocks, and inconsistent data access.

------------------------------------------------------------
How to Run:
In your terminal:
python filename.py

Example:
python rlock_test.py
