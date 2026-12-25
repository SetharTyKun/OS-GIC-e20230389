# Class Activity 5 - Semaphores

- **Student Name:** Vuon Sethar Tykun
- **Student ID:** e20230389
- **Programming Language Used:** Python 3

## How to Run

    python3 task1_particles/particles_before.py
    python3 task1_particles/particles_after.py    # stop with Ctrl+C
    python3 task2_hello/hello_before.py
    python3 task2_hello/hello_after.py

---

## Task 1A: Particle Pair Buffer Before Semaphores

![Particle simulation before semaphores](screenshots/task1_before_semaphore.png)

- What error or incorrect behavior appeared: the packager took `M1-1-P1 + M2-1-P1` and stopped with `Pairs are incorrect`.
- Why did this happen without semaphore protection: a producer can be interrupted between adding P1 and P2, so another machine's particle lands between them.

---

## Task 1B: Particle Pair Buffer After Semaphores

![Particle simulation after semaphores](screenshots/task1_after_semaphore.png)

- Number of producer machines: 3
- Buffer capacity: 100 particles (50 pairs)
- Semaphores used: `empty_pairs` (50), `full_pairs` (0), `mutex` (1)
- Produced pair count shown in screenshot: 253
- Packaged pair count shown in screenshot: 231
- Did any error appear during normal operation? No.

---

## Task 2A: HELLO Before Semaphores

![HELLO before semaphores](screenshots/task2_before_semaphore.png)

- Output before semaphore ordering: `LHLOE`, `HEOLL`, `LHLOE`, `LHOLE`, `HLEOL`
- Why this output can be wrong or unpredictable: the three threads run independently, and the scheduler and random delays decide which prints next.

---

## Task 2B: HELLO After Semaphores

![HELLO after semaphores](screenshots/task2_after_semaphore.png)

- Processes or threads used: three threads
- Semaphores used: `after_e` (0), `after_l` (0)
- Final output: `HELLO`, exit status 0

---

## Questions

1. **Why does a producer need to wait before adding a pair?** The buffer must have two free slots, or it would exceed 100 particles.
2. **Why does the consumer need to wait before removing a pair?** A complete pair must be in the buffer, or it would fetch from an empty one.
3. **Which semaphore protects the critical section?** `mutex`.
4. **How does the program verify a pair?** Each particle stores (machine, pair ID, P1/P2). The machine and pair ID must match, in P1 then P2 order.
5. **Why can letters print in the wrong order without semaphores?** Nothing makes one thread wait for another.
6. **What forces H to print before E, L, L and O?** Process 1 prints H then E in program order, then releases `after_e`. Process 2 waits for it, and Process 3 waits for `after_l` from Process 2.
7. **What could cause deadlock?** A producer taking `mutex` before `empty_pairs` with a full buffer would wait while holding the lock, so the consumer could never free space. In Task 2, a missing release would leave a thread waiting forever.

---

## Reflection

Counting semaphores track free space and ready pairs, a mutex keeps each pair together, and semaphores starting at 0 control the order in which threads run.
