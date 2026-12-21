import csv

with open("q4_sales_export_250.csv", mode="r", encoding="utf-8-sig") as infile:
    reader = csv.DictReader(infile)
    clean_whatsapp = []
    seen_whatsapp = set()
    total_cost = 0
    duplicate_transaction = 0
    unpaid_transaction = 0
    other_years = 0

    for (row_num, data) in enumerate(reader, start=2):
        row2 = " ".join(data["Client_Name"].split()).title()
        row2 = row2.split()

        if len(row2) != 2:
            continue

        row2 = " ".join(row2)

        row3 = data["Email"].strip().lower()

        if row3.count("@") != 1:
            continue

        email_parts = row3.split("@")

        if not email_parts[0] or "." not in email_parts[1]:
            continue

        if email_parts[1].startswith(".") or email_parts[1].endswith("."):
            continue

        row6 = data["Amount"].strip()

        if not row6:
            continue

        try:
            row6 = int(row6.replace(",", "").replace("₦", "").replace(" ", ""))
        except ValueError:
            continue

        if row6 < 50000 or row6 > 200000:
            continue

        row5 = data["Status"].upper().strip()

        if not "PAID" == row5:
            unpaid_transaction += 1
            continue

        row4 = "".join(data["Phone"].split())
        row4 = row4.replace("-", "")

        if len(row4) != 11 or not row4.isdigit():
            continue

        row4 = "234" + row4[1:]

        row1 = data["Order_Date"].split("-")
        year, month, date = row1

        if "2026" != year:
            other_years += 1
            continue

        year = year[2:]
        row1 = date, month, year
        row1 = "/".join(row1)

        row0 = data["Order_ID"]

        if row0 in seen_whatsapp:
            duplicate_transaction += 1
            continue

        seen_whatsapp.add(row0)
        total_cost += row6

        clean_whatsapp.append({
            "Order_ID": row0,
            "Order_Date": row1,
            "Client_Name": row2,
            "Email": row3,
            "Phone": row4,
            "Status": row5,
            "Amount": row6
        })

with open("primetech_sales_cleaned.csv", mode="w", newline="", encoding="utf-8") as file:
    fieldname = [
        "Order_ID", "Order_Date", "Client_Name",
        "Email", "Phone", "Status", "Amount"
    ]

    writer = csv.DictWriter(file, fieldnames=fieldname)
    writer.writeheader()
    writer.writerows(clean_whatsapp)

print("successful! primetech_sales_cleaned.csv has been created")
print("Total raw records:", 250)
print("Total cleaned records:", len(clean_whatsapp))
print("Number of duplicate records removed:", duplicate_transaction)
print("Number of unpaid records excluded:", unpaid_transaction)
print("Number of transactions for other years excluded:", other_years)
print("Total transaction value:", total_cost)