# Logging Project (ATM Depot) — Progress Tracker

**Project:** Codecademy MLE Path → Logging in Python → *Logging project (BankAccount ATM script)*
**Work in:** `Logging_PROJECT.ipynb` (writes `bank.py`, runs it, and shows `formatted.log`)
**Lesson notes:** `../../../Notes/SWE-ML/Logging_Python_Lesson.ipynb`

---

## Status: COMPLETE (11/17/26). Code stored as you submitted it; review fixes below are not applied yet.

## Checklist
- [x] `import logging` + `sys`
- [x] Logger: `getLogger(__name__)`, `StreamHandler(sys.stdout)`, `addHandler`, `setLevel(INFO)`
- [x] Replace `print()`s with `logger.error` / `warning` / `info`
- [x] `Formatter('%(asctime)s - %(message)s')` on the stream handler
- [x] `FileHandler('formatted.log')` with the same formatter, added to the logger
- [ ] Optional: apply the review fixes

## Results (from the notebook runs)
| run | input | final balance |
|---|---|---|
| 1 | pin 1234, deposit 50, withdraw 30 | **70.0** (should be 120; see bug 1) |
| 2 | bad pin → 1234, deposit -5, withdraw 500 | **95.0** (overdraw rejected) |
| 3 | pin 1234, deposit `abc`, withdraw `xyz` | **100** |

## Review: bugs / fixes
1. **Positive deposits do nothing.** The `+= amount` and success logs are indented inside `if amount < 0:`.
   Dedent those 5 lines one level.
2. `withdraw()`'s `except ValueError` says "...to deposit". It should say "...to withdraw".
3. `"Status: Failed"` is logged at `info`. `error` fits better.
4. The formatter has no `%(levelname)s`, so ERROR and INFO lines look the same.
5. A leading `\n` in a message splits the log entry across two lines.

## Concepts (Q&A 11/17/26)
- `__init__` = initializer (`__new__` builds the object; `__init__` sets it up). People call it the constructor.
- `__name__` = the module's name; it's `"__main__"` when the file is run directly. `getLogger(__name__)` names the logger after its module.
- logger = makes messages; handler = sends them somewhere (console/file); `addHandler` connects the two.
  A new logger's default level is WARNING, so you need `setLevel(INFO)` to see `info`.
