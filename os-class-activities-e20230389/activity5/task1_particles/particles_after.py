# Task 1 AFTER: shared particle buffer protected by semaphores
import os
import random
import threading
import time
from collections import deque

CAPACITY = 100          # particles = 50 pairs
PRODUCERS = 3
buffer = deque()
produced = 0
packaged = 0

empty_pairs = threading.Semaphore(CAPACITY // 2)   # free pair spaces
full_pairs = threading.Semaphore(0)                # pairs ready to package
mutex = threading.Semaphore(1)                     # protects buffer and counters


def fail(message):
    print(message, flush=True)
    os._exit(1)


def status():
    print(f"Produced pairs: {produced} | Packaged pairs: {packaged} "
          f"| Buffer particles: {len(buffer)}", flush=True)


def producer(machine):
    global produced
    pair_id = 0
    while True:
        pair_id += 1
        p1 = (machine, pair_id, "P1")
        p2 = (machine, pair_id, "P2")

        empty_pairs.acquire()          # wait for two free slots
        mutex.acquire()
        if len(buffer) + 2 > CAPACITY:
            fail("The producing machine is broken")
        buffer.append(p1)              # P1 and P2 go in consecutive slots
        buffer.append(p2)
        produced += 1
        status()
        mutex.release()
        full_pairs.release()

        time.sleep(random.uniform(0.2, 0.6))   # only to keep output readable


def consumer():
    global packaged
    while True:
        full_pairs.acquire()           # wait for a complete pair
        mutex.acquire()
        if len(buffer) < 2:
            fail("The packaging machine is broken")
        a = buffer.popleft()
        b = buffer.popleft()
        if a[:2] != b[:2] or (a[2], b[2]) != ("P1", "P2"):
            fail("Pairs are incorrect")
        packaged += 1
        status()
        mutex.release()
        empty_pairs.release()

        time.sleep(0.15)               # only to keep output readable


for m in range(1, PRODUCERS + 1):
    threading.Thread(target=producer, args=(m,), daemon=True).start()

try:
    consumer()
except KeyboardInterrupt:
    print("\nStopped by user (Ctrl+C)")
