# transactly

A small Python script that reads a bank statement CSV, sorts every transaction
into a category (Income, Transport, Bills, Food, Other) using simple keyword
rules, and prints a monthly spending summary. It also saves the report to
`summary.txt`.

## How to run

1. Make sure Python 3 is installed (`py -V` to check).
2. Put your statement in `transactions.csv` with columns
   `Date,Description,Amount`.
3. Run:

   ```
   py categorizer.py
   ```

The summary prints in the terminal and is also saved to `summary.txt`.
Rows with missing or non-number amounts are skipped and reported, so one bad
row never crashes the whole report.

## What I learned

1. CSV values always arrive as text — amounts had to be converted with
   `float()` before any math was possible.
2. Keyword rules must be specific and ordered: generic words like
   "POS TRANSFER" appear in almost every row, so they can't tell categories
   apart.
