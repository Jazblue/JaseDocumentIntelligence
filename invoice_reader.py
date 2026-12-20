from dotenv import load_dotenv

load_dotenv()
import os
from azure.ai.documentintelligence import DocumentIntelligenceClient
from azure.core.credentials import AzureKeyCredential


def read_invoice(file_path):
    endpoint = os.getenv("AZURE_DOCUMENT_INTELLIGENCE_ENDPOINT")
    key = os.getenv("AZURE_DOCUMENT_INTELLIGENCE_KEY")

    if not endpoint or not key:
        raise ValueError("Azure connection settings are missing.")

    client = DocumentIntelligenceClient(
        endpoint=endpoint,
        credential=AzureKeyCredential(key)
    )

    with open(file_path, "rb") as invoice:
        poller = client.begin_analyze_document(
            "prebuilt-invoice",
            body=invoice,
            content_type="application/octet-stream"
        )

    result = poller.result()

    invoice_data = {}

    for document in result.documents:
        fields = document.fields

        field_mapping = {
            "VendorName": "Supplier",
            "InvoiceId": "InvoiceNumber",
            "InvoiceDate": "InvoiceDate",
            "DueDate": "DueDate",
            "SubTotal": "Subtotal",
            "TotalTax": "VAT",
            "InvoiceTotal": "Total"
        }

        for azure_field, our_field in field_mapping.items():
            field = fields.get(azure_field)

            if field:
                invoice_data[our_field] = field.content
            else:
                invoice_data[our_field] = ""

    invoice_data["Filename"] = os.path.basename(file_path)

    print("\n--- STRUCTURED INVOICE DATA ---")

    for name, value in invoice_data.items():
        print(f"{name}: {value}")

    return invoice_data
