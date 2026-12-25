# Class Activity 6 - Deadlock Simulation

- **Student Name:** Vuon Sethar Tykun
- **Student ID:** e20230389
- **Programming Language Used:** Python 3

## How to Run

    python3 task1_deadlock/bank_deadlock.py
    python3 task2_prevention/bank_no_deadlock.py

---

## Task 1: Deadlock Version

![Deadlock version](screenshots/task1_deadlock.png)

- Shared resources: Account A and Account B, each with its own lock
- Transaction 1: transfer 100 from Account A to Account B
- Transaction 2: transfer 200 from Account B to Account A
- Deadlock message shown: `Deadlock detected: transactions are stuck`
- Explanation of why the program got stuck: Worker 1 holds A and waits for B, while Worker 2 holds B and waits for A. Neither releases its lock, so neither can continue.

---

## Task 2: Deadlock Prevention Version

![Deadlock prevention](screenshots/task2_prevention.png)

- Prevention strategy used: one shared semaphore mutex around the whole transfer
- Semaphore mutex initial value: 1
- Starting total: 2000
- Final total: 2000
- Did both transfers complete? Yes
- Why no deadlock occurred: a worker needs only the mutex and never holds one lock while waiting for another.

---

## The Four Deadlock Conditions in Task 1

- **Mutual exclusion:** only one worker can hold an account lock.
- **Hold and wait:** each worker keeps its first account while waiting for the second.
- **No preemption:** a lock cannot be taken away from the worker holding it.
- **Circular wait:** Worker 1 waits for Worker 2, and Worker 2 waits for Worker 1.

---

## Questions

1. **What are the two shared resources?** Account A and Account B.
2. **Which section creates hold-and-wait?** `target.lock.acquire()` runs while the worker still holds `source.lock`.
3. **How does Task 1 create circular wait?** The workers lock the two accounts in opposite orders: A then B, and B then A.
4. **Why does Task 1 need a watchdog?** A blocked `acquire()` never returns by itself, so the program would hang silently.
5. **How does the single mutex prevent deadlock?** Only one transfer runs at a time, and no second lock is requested.
6. **Which condition does Task 2 remove?** Hold-and-wait, and so circular wait cannot form. Mutual exclusion still applies.
7. **Why must the total stay unchanged?** A transfer only moves money: the amount taken from one account is added to the other.

---

## Reflection

Banks, databases and file systems must plan how locks are taken. One global mutex is simple and safe but allows only one transfer at a time. A consistent lock order would allow more work in parallel.
