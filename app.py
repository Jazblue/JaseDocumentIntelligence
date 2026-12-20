
import streamlit as st
import tempfile
import os
import pandas as pd

from invoice_reader import read_invoice
from google_sheets import add_invoice


# Page configuration
st.set_page_config(
    page_title="Jase Document Intelligence",
    page_icon="📄",
    layout="wide"
)

st.title("📄 Jase Document Intelligence")
st.caption("Powered by Azure AI Document Intelligence")

st.divider()

# Invoice upload
st.subheader("Invoice Scanner")
st.write("Upload a PDF or image to automatically extract invoice information.")

uploaded_file = st.file_uploader(
    "Choose an invoice",
    type=["pdf", "jpg", "jpeg", "png"]
)

# Process uploaded invoice
if uploaded_file:

    st.success(f"Uploaded: {uploaded_file.name}")

    if st.button("Process Invoice", type="primary"):

        temp_path = None

        try:
            with tempfile.NamedTemporaryFile(
                delete=False,
                suffix=os.path.splitext(uploaded_file.name)[1]
            ) as temp_file:
                temp_file.write(uploaded_file.getvalue())
                temp_path = temp_file.name

            with st.spinner("Azure AI is analysing your invoice..."):
                invoice_data = read_invoice(temp_path)

            invoice_data["Filename"] = uploaded_file.name

            st.session_state["invoice_data"] = invoice_data

            st.session_state.pop("confirmed_invoice", None)
            st.session_state.pop("sheets_saved", None)

            st.success("Invoice processed successfully!")

        except Exception as e:
            st.error(f"Invoice processing failed: {e}")

        finally:
            if temp_path and os.path.exists(temp_path):
                os.remove(temp_path)


# Invoice review section
if "invoice_data" in st.session_state:

    invoice_data = st.session_state["invoice_data"]

    st.divider()
    st.subheader("Review & Correct Invoice")

    st.info(
        "Check the extracted information below. "
        "You can edit any field before confirming."
    )

    with st.form("invoice_review"):

        supplier = st.text_input(
            "Supplier",
            value=invoice_data.get("Supplier", "")
        )

        invoice_number = st.text_input(
            "Invoice Number",
            value=invoice_data.get("InvoiceNumber", "")
        )

        invoice_date = st.text_input(
            "Invoice Date",
            value=invoice_data.get("InvoiceDate", "")
        )

        due_date = st.text_input(
            "Due Date",
            value=invoice_data.get("DueDate", "")
        )

        col1, col2, col3 = st.columns(3)

        with col1:
            subtotal = st.text_input(
                "Subtotal",
                value=invoice_data.get("Subtotal", "")
            )

        with col2:
            vat = st.text_input(
                "VAT",
                value=invoice_data.get("VAT", "")
            )

        with col3:
            total = st.text_input(
                "Total",
                value=invoice_data.get("Total", "")
            )

        confirmed = st.form_submit_button(
            "Confirm Invoice",
            type="primary"
        )

    # Save and send confirmed invoice
    if confirmed:

        corrected_invoice = {
            "Supplier": supplier,
            "InvoiceNumber": invoice_number,
            "InvoiceDate": invoice_date,
            "DueDate": due_date,
            "Subtotal": subtotal,
            "VAT": vat,
            "Total": total,
            "Filename": invoice_data.get("Filename", "")
        }

        st.session_state["confirmed_invoice"] = corrected_invoice

        try:
            with st.spinner("Checking Google Sheets for duplicates..."):
                added = add_invoice(corrected_invoice)

            if added:
                st.session_state["sheets_saved"] = True

                st.success(
                    "Invoice confirmed and successfully added to Google Sheets!"
                )

            else:
                st.session_state["sheets_saved"] = False

                st.warning(
                    "Duplicate invoice detected! "
                    "This invoice is already registered "
                    "and was not added again."
                )

        except Exception as e:
            st.session_state["sheets_saved"] = False

            st.error(
                f"Google Sheets upload failed: {e}"
            )


# Display confirmed invoice
if "confirmed_invoice" in st.session_state:

    st.divider()
    st.subheader("Confirmed Invoice")

    confirmed_invoice = st.session_state["confirmed_invoice"]

    st.dataframe(
        pd.DataFrame([
            {"Field": key, "Value": value}
            for key, value in confirmed_invoice.items()
        ]),
        width="stretch",
        hide_index=True
    )

    # CSV download
    csv_data = pd.DataFrame(
        [confirmed_invoice]
    ).to_csv(index=False)

    st.download_button(
        "Download Confirmed Invoice (CSV)",
        data=csv_data,
        file_name="confirmed_invoice.csv",
        mime="text/csv"
    )
