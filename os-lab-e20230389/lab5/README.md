# Lab 5 — Threads and Completion: individual report

- Student name/ID: Vuon Sethar Tykun / e20230389
- Ubuntu username and environment: gic-vuon-sethar-tykun, shared Ubuntu server (i4gic-os)
- My values (`oslab values lab5`): id_a = 4, id_b = 9, steps_a = 2, steps_b = 4
- Files: `two_workers.c`, `evidence/normal.txt`, `evidence/changed.txt`

## What I Did

| Step | My line or command | What it printed |
|---|---|---|
| The program before I added any join | a temporary copy with the joins and report line removed | `main finishing` |
| The join of worker A and the test of its return code | `rc = pthread_join(ta, NULL);` then `if (rc) { fprintf(stderr, "join A: %s\n", strerror(rc)); return 1; }` | nothing (the join succeeded) |
| The join of worker B and the test of its return code | `rc = pthread_join(tb, NULL);` then `if (rc) { fprintf(stderr, "join B: %s\n", strerror(rc)); return 1; }` | nothing (the join succeeded) |
| The report line, and where it is in the program | `printf("A result=%d B result=%d\n", a.result, b.result);` after both joins, before `main finishing` | `A result=8 B result=36` |
| The changed case (A 0 steps, B 1 step): my prediction and the result | copy with `a = {4, 0, 0}, b = {9, 1, 0}`; no prediction noted in this report | `A result=0 B result=9` |

## Explanation

Main can safely read `a.result` after the join because a successful `pthread_join` means worker A has ended, and its writes are visible to main. Threads share one address space, so main reads the same `a` that the worker updated. The 20 ms delay only slows each step; it neither makes another thread wait nor protects any data. In `threads/trace.csv`, A and B both read the shared value before either writes it, so from 0 both write 1 and one update is lost. A shared field would need protection such as a mutex around the whole read, add and write; joining afterwards would not prevent the overlap.

## What My Tests Do Not Prove

Three passing runs cannot show that every possible thread schedule is safe. A race or a missing join could still give a wrong result under different timing.

## AI Note (optional)

I used Claude to help organize and word this report. I checked the program with `oslab check lab5` (5/5) and the saved runs.
