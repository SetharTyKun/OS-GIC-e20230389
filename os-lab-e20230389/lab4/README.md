# Lab 4 — Redirection and Pipelines: individual report

- Name / student ID: Vuon Sethar Tykun / e20230389
- Linux account: gic-vuon-sethar-tykun
- Personal status and other word: paid, pass

## Commands I Used

The full list is in `evidence/commands.txt`.

| Stage | My command | Input received | Output produced |
|---|---|---|---|
| Select exact first field | `grep '^paid,' data/events.csv \| tee evidence/selected.txt` | `data/events.csv` | `paid,4`, `paid,7`, `paid,5` |
| Extract field 2 | `grep '^paid,' data/events.csv \| cut -d, -f2 \| tee evidence/fields.txt` | the 3 selected rows | `4`, `7`, `5` |
| Count selected records | `grep '^paid,' data/events.csv \| wc -l > evidence/normal.txt` | the 3 selected rows | `3` |
| Save stdout and stderr separately | `cat data/missing.csv > evidence/stdout.txt 2> evidence/stderr.txt` | a file that does not exist | empty `stdout.txt`, diagnostic in `stderr.txt` |
| Save exit status immediately | `printf '%s\n' "$?" > evidence/status.txt` | status of the `cat` command | `1` in `status.txt` |

Each stage passes its stdout to the next one: `grep` keeps whole rows, `cut` reduces them to the quantity, and `wc -l` (used in place of `cut`) reduces them to a count.

## What My Tests Show

| Test | Expected | Observed | Mistake it would catch |
|---|---|---|---|
| Original records | 3 exact matches | 3 | Counting quantities (sum 16) instead of records |
| No match | 0 records | 0 | Matching the header or the other word |
| One added match plus a look-alike | 4 records | 4 | Prefix matching that also counts `paid-late` |
| Missing input | empty stdout, diagnostic on stderr, nonzero status | empty stdout, diagnostic on stderr, status 1 | Mixing errors into normal output |

The two-line `edge.txt` (0, then 4) also catches using `>` for the second test, which would discard the first result.

## Explain the Commands

1. **Why does the comma in `grep '^paid,'` matter?** It marks the end of the first field. Without it, `paid-late,72` would also match.
2. **Why does `wc -l` count records here, rather than add quantities?** It counts newline-terminated lines, and each record is one line. It does not read the values.
3. **Where did you use `>>`, and what would `>` do instead?** I used it to add the changed-input count to `evidence/edge.txt`. `>` would replace the file and lose the no-match result.
4. **What does `tee` do that `>` alone does not?** It writes to the file and also passes the output on, so I can see it on screen.
5. **Why must `$?` be read immediately after the command being checked?** It holds only the most recent status, so another command would replace it.
6. **Why can `cat missing-file | wc -l` report pipeline status 0?** A pipeline normally returns the status of its last command. `wc` succeeds in counting zero lines even though `cat` failed.

## Limits and Evidence

These commands assume simple comma-separated text without quoted commas. Saved results describe one run; they do not prove every future input works or who typed a command.

Checkpoint: from `data/garden.csv` I saved the 2 matching rows to `evidence/checkpoint-selected.txt` and the count `2` to `checkpoint.txt`.

## Optional Work / AI Note

Challenge: `cat data/events.csv data/not-present.csv 2>&1 | tee evidence/challenge.txt` sends stderr into the pipe, so both the CSV lines and the diagnostic are shown and saved. Without `2>&1`, the diagnostic skips `tee`.

AI note: I used Claude to help organize and word this report.
