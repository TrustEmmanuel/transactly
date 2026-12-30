# ============================================================
# transactly - Bank Transaction Categorizer
# ============================================================
# Step 1: open transactions.csv and print every row.
# Step 2: sort each row into a category using keyword rules.
# Step 3: add up totals per category and print a summary.
# Step 4: skip junk rows gracefully, save the report to a file.
# Coming later:
#   - README (what it does, how to run it, 2 things learned)
# ============================================================

import csv

CSV_FILE = "transactions.csv"
REPORT_FILE = "summary.txt"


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
    """Return totals, counts, and a list of rows that had to be skipped."""
    totals = {}
    counts = {}
    skipped = []
    for row in transactions:
        description = row["Description"].strip()
        amount = safe_float(row["Amount"])
        if not description or amount is None:
            skipped.append(row)  # junk row: note it and move on
            continue
        category = categorize(description)
        totals[category] = totals.get(category, 0.0) + amount
        counts[category] = counts.get(category, 0) + 1
    return totals, counts, skipped
# ===== END: Step 3 =====


# ===== START: Step 4 - Safe number reading + report building =====
def safe_float(text):
    """Convert text to a float; return None when the text is not a number."""
    try:
        return float(text)
    except ValueError:
        return None


def build_report(totals, counts, income, spent):
    """Turn the totals into one readable block of text."""
    lines = ["=== Monthly Summary ==="]
    for category in totals:
        lines.append(f"{category:<12} N{totals[category]:>12,.2f}  ({counts[category]} transactions)")
    lines.append("-" * 42)
    lines.append(f"Income:        N{income:,.2f}")
    lines.append(f"Total spent:   N{spent:,.2f}")
    lines.append(f"Left over:     N{income - spent:,.2f}")
    return "\n".join(lines)


def save_report(text, filename=REPORT_FILE):
    """Write the report text to a file."""
    with open(filename, "w", encoding="utf-8") as file:
        file.write(text)
    print(f"Report saved to {filename}")
# ===== END: Step 4 =====


# ===== START: Main program =====
def main():
    transactions = load_transactions(CSV_FILE)
    totals, counts, skipped = summarize(transactions)

    income = totals.get("Income", 0.0)
    spent = sum(amount for cat, amount in totals.items() if cat != "Income")

    report = build_report(totals, counts, income, spent)
    print(report)
    save_report(report)

    if skipped:
        print(f"\nSkipped {len(skipped)} unreadable row(s):")
        for row in skipped:
            print(f"  - {row}")


if __name__ == "__main__":
    main()
# ===== END: Main program =====
