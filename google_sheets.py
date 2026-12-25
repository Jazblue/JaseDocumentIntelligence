
import os
import json

from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from googleapiclient.discovery import build



SCOPES = ["https://www.googleapis.com/auth/spreadsheets"]

SPREADSHEET_ID = "1RoZCP3MXG3i__b5IY_GATpH_F-OmFJJtymSB6To3Q4M"


def connect_google_sheets():
    credentials = None
    token_dir = os.path.dirname("credentials/google_token.json")
    if token_dir and not os.path.exists(token_dir):
        os.makedirs(token_dir, exist_ok=True)
    token_file = "credentials/google_token.json"
    client_file = "credentials/google_credentials.json"

    if os.path.exists(token_file):
        credentials = Credentials.from_authorized_user_file(
            token_file, SCOPES
        )

    if not credentials or not credentials.valid:
        if credentials and credentials.expired and credentials.refresh_token:
            credentials.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                client_file, SCOPES
            )
            credentials = flow.run_local_server(port=0)

        with open(token_file, "w") as token:
            token.write(credentials.to_json())

    service = build("sheets", "v4", credentials=credentials)

    return service



def add_invoice(invoice_data):
    service = connect_google_sheets()

    supplier = invoice_data.get("Supplier", "").strip().casefold()
    invoice_number = invoice_data.get("InvoiceNumber", "").strip().casefold()

    if not invoice_number:
        raise ValueError("Invoice number is missing. Cannot check for duplicates.")

    # Read existing supplier and invoice numbers
    existing = service.spreadsheets().values().get(
        spreadsheetId=SPREADSHEET_ID,
        range="Sheet1!A:B"
    ).execute()

    existing_rows = existing.get("values", [])

    # Check whether this invoice already exists
    for row in existing_rows:
        if len(row) >= 2:
            existing_supplier = row[0].strip().casefold()
            existing_number = row[1].strip().casefold()

            if (
                existing_supplier == supplier
                and existing_number == invoice_number
            ):
                print("Duplicate invoice detected. Not added.")
                return False

    # Add the new invoice if no duplicate exists
    values = [[
        invoice_data.get("Supplier", ""),
        invoice_data.get("InvoiceNumber", ""),
        invoice_data.get("InvoiceDate", ""),
        invoice_data.get("DueDate", ""),
        invoice_data.get("Subtotal", ""),
        invoice_data.get("VAT", ""),
        invoice_data.get("Total", ""),
        invoice_data.get("Filename", "")
    ]]

    service.spreadsheets().values().append(
        spreadsheetId=SPREADSHEET_ID,
        range="Sheet1!A:H",
        valueInputOption="USER_ENTERED",
        insertDataOption="INSERT_ROWS",
        body={"values": values}
    ).execute()

    print("Invoice successfully added to Google Sheets!")
    return True
