# Task 1: each worker locks its source account first, so they can deadlock
import os
import threading
import time


class Account:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance
        self.lock = threading.Semaphore(1)


waiting = {}   # worker name -> account it is waiting for


def transfer(source, target, amount):
    me = threading.current_thread().name
    print(f"{me} started: transfer {amount} from {source.name} to {target.name}", flush=True)
    source.lock.acquire()
    print(f"{me} locked {source.name}", flush=True)
    time.sleep(0.1)                        # let the other worker take its first lock
    print(f"{me} waiting for {target.name}", flush=True)
    waiting[me] = target.name
    target.lock.acquire()                  # hold-and-wait happens here
    del waiting[me]
    source.balance -= amount
    target.balance += amount
    print(f"{me} transfer completed", flush=True)
    target.lock.release()
    source.lock.release()


a = Account("Account A", 1000)
b = Account("Account B", 1000)
print(f"Starting balances: A={a.balance} B={b.balance}", flush=True)

workers = [
    threading.Thread(target=transfer, args=(a, b, 100), name="Worker 1", daemon=True),
    threading.Thread(target=transfer, args=(b, a, 200), name="Worker 2", daemon=True),
]
for w in workers:
    w.start()

deadline = time.time() + 3                 # watchdog: allow 3 seconds
for w in workers:
    w.join(max(0, deadline - time.time()))

if any(w.is_alive() for w in workers):
    print("Deadlock detected: transactions are stuck")
    for name, account in sorted(waiting.items()):
        print(f"{name} is waiting for {account}")
    print(f"Balances unchanged: A={a.balance} B={b.balance}", flush=True)
    os._exit(1)

print(f"Final balances: A={a.balance} B={b.balance}")
