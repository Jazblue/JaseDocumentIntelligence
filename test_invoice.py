from invoice_reader import read_invoice

file_path = "brightstar_test_invoice.pdf"

invoice_data = read_invoice(file_path)

print("\nInvoice successfully captured.")
print(f"Supplier: {invoice_data['Supplier']}")
print(f"Invoice number: {invoice_data['InvoiceNumber']}")
print(f"Total: {invoice_data['Total']}")