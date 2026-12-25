# Task 2 AFTER: semaphores force the order HELLO
import threading

after_e = threading.Semaphore(0)    # released when H and E are printed
after_l = threading.Semaphore(0)    # released when both L are printed


def process1():
    print("H", end="", flush=True)
    print("E", end="", flush=True)
    after_e.release()


def process2():
    after_e.acquire()
    print("L", end="", flush=True)
    print("L", end="", flush=True)
    after_l.release()


def process3():
    after_l.acquire()
    print("O", end="", flush=True)


# Started in reverse order on purpose: the semaphores still give HELLO
workers = [threading.Thread(target=f) for f in (process3, process2, process1)]
for w in workers:
    w.start()
for w in workers:
    w.join()
print()
