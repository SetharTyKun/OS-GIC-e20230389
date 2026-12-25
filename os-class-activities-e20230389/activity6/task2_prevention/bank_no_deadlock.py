# Task 2: one semaphore mutex (initialized to 1) protects the whole transfer
import threading
import time


class Account:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance


mutex = threading.Semaphore(1)


def transfer(source, target, amount):
    me = threading.current_thread().name
    mutex.acquire()
    try:
        time.sleep(0.1)
        source.balance -= amount
        target.balance += amount
        print(f"{me} transferred {amount} from {source.name} to {target.name}", flush=True)
    finally:
        mutex.release()


a = Account("A", 1000)
b = Account("B", 1000)
start_total = a.balance + b.balance
print(f"Starting balances: A={a.balance} B={b.balance}")
print(f"Starting total: {start_total}", flush=True)

workers = [
    threading.Thread(target=transfer, args=(a, b, 100), name="Worker 1"),
    threading.Thread(target=transfer, args=(b, a, 200), name="Worker 2"),
]
for w in workers:
    w.start()
for w in workers:
    w.join()

print(f"Final A: {a.balance}")
print(f"Final B: {b.balance}")
print(f"Final total: {a.balance + b.balance}")
if a.balance + b.balance == start_total:
    print("No deadlock occurred")
