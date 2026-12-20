import os
AZURE_ENDPOINT = os.getenv("AZURE_DOCUMENT_INTELLIGENCE_ENDPOINT")
AZURE_KEY = os.getenv("AZURE_DOCUMENT_INTELLIGENCE_KEY")
if not AZURE_ENDPOINT or not AZURE_KEY:
    raise ValueError("Azure connection settings are missing.")
