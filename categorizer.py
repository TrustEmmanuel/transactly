# ============================================================
# transactly - Bank Transaction Categorizer
# ============================================================
# Step 1: open transactions.csv and print every row.
# Step 2: sort each row into a category using keyword rules.
# Step 3: add up totals per category and print a summary.
# Coming later:
#   - Handle junk rows gracefully, save the report to a file
# ============================================================

import csv

CSV_FILE = "transactions.csv"


# ===== START: Step 1 - Load transactions from CSV =====
def load_transactions(filename):
    """Open the CSV and return a list of rows, each row a dict."""
    with open(filename, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        return list(reader)
# ===== END: Step 1 =====


# ===== START: Step 2 - Sort a description into a category =====
# Rules are checked top-to-bottom; the FIRST keyword that appears
# in the description wins. We upper() the text so matching does
# not care about small/capital letters.
CATEGORY_RULES = [
    ("Income", ["SALARY"]),
    ("Transport", ["UBER", "BOLT", "FILLING STATION"]),
    ("Bills", ["DSTV", "EKEDC", "ELECTRICITY", "WATER BILL", "DATA BUNDLE", "AIRTIME"]),
    ("Food", ["SHOPRITE", "CHICKEN REPUBLIC", "DOMINOS", "PIZZA", "KFC"]),
]


def categorize(description):
    """Return the category whose keyword appears in the description."""
    text = description.upper()
    for category, keywords in CATEGORY_RULES:
        for keyword in keywords:
            if keyword in text:
                return category
    return "Other"  # fallback when no rule matches
# ===== END: Step 2 =====


# ===== START: Step 3 - Sum amounts per category =====
def summarize(transactions):
    """Return two dicts: category -> total amount, category -> count."""
    totals = {}
    counts = {}
    for row in transactions:
        category = categorize(row["Description"])
        amount = float(row["Amount"])  # text -> number (the Step 1 quiz answer!)
        totals[category] = totals.get(category, 0.0) + amount
        counts[category] = counts.get(category, 0) + 1
    return totals, counts
# ===== END: Step 3 =====


# ===== START: Main program =====
def main():
    transactions = load_transactions(CSV_FILE)
    totals, counts = summarize(transactions)

    print("=== Monthly Summary ===")
    for category in totals:
        print(f"{category:<12} N{totals[category]:>12,.2f}  ({counts[category]} transactions)")

    income = totals.get("Income", 0.0)
    spent = sum(amount for cat, amount in totals.items() if cat != "Income")
    print("-" * 42)
    print(f"Income:        N{income:,.2f}")
    print(f"Total spent:   N{spent:,.2f}")
    print(f"Left over:     N{income - spent:,.2f}")


if __name__ == "__main__":
    main()
# ===== END: Main program =====
