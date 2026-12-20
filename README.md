# Jase Document Intelligence

An Azure AI-powered invoice extraction application built with Python and Streamlit. Upload an invoice, review the extracted information, and save confirmed records to Google Sheets.

## Overview

Jase Document Intelligence uses **Azure AI Document Intelligence** and its prebuilt invoice model to extract structured information from PDF and image invoices. The application presents the results in an editable review form before the user confirms them.

This project demonstrates practical integration between Azure AI services, a Python application, and the Google Sheets API.

## Screenshots

The screenshots below show the application workflow, from invoice processing through to saving the extracted data.

### 1. Invoice processing interface

![Jase Document Intelligence application interface](jase1document.PNG)

### 2. Extracted invoice information

![Extracted invoice details for review](jase2document.PNG)

### 3. Google Sheets integration

![Confirmed invoice record in Google Sheets](jase3documentgooglesheets.PNG)

## Features

- Upload PDF, JPG, JPEG and PNG invoices.
- Extract supplier name, invoice number, invoice date, due date, subtotal, VAT and total.
- Review and correct extracted fields before saving.
- Send confirmed invoice records to Google Sheets.
- Check for duplicates using supplier name and invoice number.
- Download the confirmed invoice data as a CSV file.

## Technology

- **Python** – application logic and integrations.
- **Streamlit** – interactive web interface.
- **Azure AI Document Intelligence** – prebuilt invoice extraction.
- **Google Sheets API** – storing confirmed invoice records.
- **Google OAuth 2.0** – authorising access to Google Sheets.
- **Pandas** – preparing CSV output.

## How it works

1. The user uploads an invoice through the Streamlit interface.
2. The application sends the document to Azure AI Document Intelligence using the `prebuilt-invoice` model.
3. Extracted fields are mapped into a structured invoice record.
4. The user reviews and edits the fields, then confirms the invoice.
5. The application checks Google Sheets for an existing supplier and invoice-number combination.
6. If it is not a duplicate, the invoice is added to the spreadsheet. Confirmed data can also be downloaded as CSV.

## Run locally

### 1. Clone the repository

```bash
git clone https://github.com/Jazblue/JaseDocumentIntelligence.git
cd JaseDocumentIntelligence
```

### 2. Create and activate a virtual environment

Windows PowerShell:

```powershell
python -m venv venv
.\\venv\\Scripts\\Activate.ps1
```

### 3. Install the Python dependencies

```bash
pip install streamlit pandas python-dotenv azure-ai-documentintelligence azure-core google-api-python-client google-auth google-auth-oauthlib
```

### 4. Configure Azure credentials

Create a `.env` file in the project root:

```env
AZURE_DOCUMENT_INTELLIGENCE_ENDPOINT=your_azure_endpoint
AZURE_DOCUMENT_INTELLIGENCE_KEY=your_azure_key
```

Use the endpoint and key from your own Azure AI Document Intelligence resource. Never commit `.env` or share your keys.

### 5. Configure Google Sheets access

1. Create or select a Google Cloud project and enable the Google Sheets API.
2. Configure an OAuth client for a Desktop application and download its client credentials JSON file.
3. Create a `credentials` folder in the project root.
4. Save the downloaded file as `credentials/google_credentials.json`.
5. On first use, the application opens the Google OAuth consent flow. The resulting token is stored locally as `credentials/google_token.json`.
6. Make sure the Google account used for authorisation has access to the target spreadsheet.

The Google Sheets integration uses the spreadsheet configured in `google_sheets.py`. Update that setting to use your own spreadsheet if required.

**Important:** Keep the `credentials` folder private. Do not commit OAuth client files, access tokens, API keys or invoice documents.

### 6. Start the application

```bash
streamlit run app.py
```

Streamlit will provide a local URL to open the application in your browser.

## Project structure

```text
JaseDocumentIntelligence/
├── app.py                 # Streamlit user interface and workflow
├── config.py              # Azure environment configuration
├── invoice_reader.py      # Azure invoice extraction
├── google_sheets.py       # Google Sheets and duplicate checking
├── export_invoice.py      # Invoice export functionality
├── test_invoice.py        # Invoice extraction test
├── test_google_sheets.py  # Google Sheets integration test
├── .gitignore             # Excludes local secrets and generated files
└── README.md
```

## Security notes

- Azure credentials are loaded from environment variables in `.env`.
- Google OAuth credentials and tokens are stored locally under `credentials/`.
- Local credentials, virtual environments and invoice files should remain outside version control.
- Use test invoices containing non-sensitive sample data when experimenting.

## Project status

The end-to-end workflow has been tested locally: invoice extraction, editable review, Google Sheets submission, duplicate detection and CSV export. This is a learning and portfolio project; it is not presented as a production-ready accounts-payable system.

## Author

Built by **Jase** as a hands-on project exploring Azure AI, Python application development and cloud service integration.

[View the project repository](https://github.com/Jazblue/JaseDocumentIntelligence)
