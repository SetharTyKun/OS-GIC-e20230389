# Lab 6 — Permissions and Access Paths: individual report

- Student name/ID: Vuon Sethar Tykun / e20230389
- Ubuntu username: gic-vuon-sethar-tykun
- My values (`oslab values lab6`): notice policy = Everyone may read the file if they know its name, but only the owner may list the folder. Only the owner may change anything. box = sealed-maple
- Files: `evidence/policy.txt`, `evidence/traversal.txt`

## What I Did

| Path | The mode I set | The part of my policy it follows |
|---|---|---|
| `private/` | 700 | Nobody else may enter the private folder |
| `private/record.txt` | 600 | Only I may read and change the record |
| `shared/` | 711 | Only the owner may list or change; others may reach a file by name |
| `shared/notice.txt` | 644 | Everyone may read; only the owner may change |

## What I Tested, and What I Only Reasoned

| Claim | A real test (command and result) | Only reasoning (and what is missing to prove it) |
|---|---|---|
| I can read and append to the private record | `printf 'owner update\n' >> private/record.txt`, then `tail -n 1 private/record.txt` printed `owner update` | — |
| A folder without `x` stops me from reading a file inside it | With `demo/sealed-maple` at 600, `ls` showed `item.txt` but `cat` gave `Permission denied`; at 700 it printed `inside` | — |
| Another student could (or could not) read my notice | `namei -l` showed the home folder as `drwxr-x---` (this shows modes, not a real access attempt) | They could not, if they are not the owner or in my group, because others have no `x` on my home folder. A second account is needed to prove it |

## Explanation

The missing execute (`x`) bit on `demo/sealed-maple` caused the failed read. The folder still had `r`, so `ls` could show the name `item.txt`, but `cat` could not use that name to reach the file. A notice with mode 644 does not override a 700 parent folder, because the system checks every folder on the path before it looks at the file's own mode. On my path, the home folder already stops other users, and `oslab-work` and `lab6` are also 700.

## What My Tests Do Not Prove

My tests were all run as the owner, so they do not show what a peer actually sees. I would need a second account, or `sudo` on a prepared machine, to try the read as another user.

## AI Note (optional)

I used Claude to help organize and word this report. I checked the modes with `stat` and `oslab check lab6`.
