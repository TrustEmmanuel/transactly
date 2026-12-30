# ============================================================
# transactly - Bank Transaction Categorizer
# ============================================================
# Step 1: open transactions.csv and print every row.
# Step 2: sort each row into a category using keyword rules.
# Coming later:
#   - Add up totals per category (monthly summary)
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


# ===== START: Main program =====
def main():
    transactions = load_transactions(CSV_FILE)
    print(f"Loaded {len(transactions)} transactions:\n")
    for row in transactions:
        category = categorize(row["Description"])
        print(f"{row['Date']} | {row['Description']} | {row['Amount']} | {category}")


if __name__ == "__main__":
    main()
# ===== END: Main program =====
