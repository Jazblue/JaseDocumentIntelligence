
import csv
import os
from invoice_reader import read_invoice

invoice_data = read_invoice("brightstar_test_invoice.pdf")

file_exists = os.path.exists("invoices.csv")

with open("invoices.csv", "a", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=invoice_data.keys())

    if not file_exists:
        writer.writeheader()

    writer.writerow(invoice_data)

print("\nInvoice saved successfully to invoices.csv")
