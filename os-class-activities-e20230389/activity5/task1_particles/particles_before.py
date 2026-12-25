# Task 1 BEFORE: shared particle buffer with NO semaphores (intentionally unsafe)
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


def fail(message):
    print(message, flush=True)
    os._exit(1)


def add_particle(particle):
    if len(buffer) >= CAPACITY:
        fail("The producing machine is broken")
    buffer.append(particle)


def fetch_particle():
    if not buffer:
        fail("The packaging machine is broken")
    return buffer.popleft()


def producer(machine):
    global produced
    pair_id = 0
    while True:
        pair_id += 1
        add_particle((machine, pair_id, "P1"))
        time.sleep(0.001)   # lets another machine cut in between P1 and P2
        add_particle((machine, pair_id, "P2"))
        produced += 1
        time.sleep(random.uniform(0.001, 0.005))


def consumer():
    global packaged
    while True:
        a = fetch_particle()
        b = fetch_particle()
        print(f"Packaging M{a[0]}-{a[1]}-{a[2]} + M{b[0]}-{b[1]}-{b[2]}", flush=True)
        if a[:2] != b[:2] or (a[2], b[2]) != ("P1", "P2"):
            fail("Pairs are incorrect")
        packaged += 1
        print(f"Produced pairs: {produced} | Packaged pairs: {packaged} "
              f"| Buffer particles: {len(buffer)}", flush=True)
        time.sleep(0.002)


for m in range(1, PRODUCERS + 1):
    threading.Thread(target=producer, args=(m,), daemon=True).start()
time.sleep(0.01)            # let some particles arrive first
consumer()
