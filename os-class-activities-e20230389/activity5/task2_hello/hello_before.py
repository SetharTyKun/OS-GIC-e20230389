# Task 2 BEFORE: three workers with NO ordering protection
import random
import threading
import time


def show(letter):
    time.sleep(random.uniform(0, 0.01))   # exposes the unpredictable scheduling
    print(letter, end="", flush=True)


def process1():
    show("H")
    show("E")


def process2():
    show("L")
    show("L")


def process3():
    show("O")


workers = [threading.Thread(target=f) for f in (process1, process2, process3)]
for w in workers:
    w.start()
for w in workers:
    w.join()
print()
