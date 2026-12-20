from invoice_reader import read_invoice
from google_sheets import add_invoice

invoice_data = read_invoice("brightstar_test_invoice.pdf")

add_invoice(invoice_data)