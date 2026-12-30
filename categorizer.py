# ============================================================
# transactly - Bank Transaction Categorizer
# ============================================================
# What this file does in Step 1:
#   1. Opens transactions.csv (a bank statement exported as CSV)
#   2. Prints every transaction so we can SEE the data loaded
#
# Later steps will add:
#   - Rules that sort each row into a category (Food, Bills, ...)
#   - A monthly summary showing totals per category
# ============================================================

import csv

CSV_FILE = "transactions.csv"


# ===== START: Step 1 - Load and print transactions =====
def load_transactions(filename):
    """Open the CSV and return a list of rows, each row a dict."""
    with open(filename, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        return list(reader)


def main():
    transactions = load_transactions(CSV_FILE)
    print(f"Loaded {len(transactions)} transactions:\n")
    for row in transactions:
        print(f"{row['Date']} | {row['Description']} | {row['Amount']}")


if __name__ == "__main__":
    main()
# ===== END: Step 1 =====
