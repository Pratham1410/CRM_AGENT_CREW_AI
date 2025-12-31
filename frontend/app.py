import streamlit as st
import requests

BACKEND_URL = "http://localhost:8000"

st.set_page_config(page_title="CRM AI Agent", layout="wide")

st.title("🤖 CRM AI Agent Dashboard")

tab1, tab2 = st.tabs(["Leads Processing", "Reviews Processing"])

# LEADS
with tab1:
    st.header("📊 Upload Leads CSV")

    leads_file = st.file_uploader(
        "Upload Leads CSV",
        type=["csv"]
    )

    if leads_file and st.button("Process Leads"):
        with st.spinner("Processing leads..."):
            response = requests.post(
                f"{BACKEND_URL}/process-leads",
                files={"file": leads_file}
            )

        data = response.json()
        st.success(f"Processed {data['total']} leads")

        for item in data["results"]:
            lead = item["lead"]
            with st.expander(f"Lead: {lead['name']} | Score: {lead['score']}"):
                st.json(item)

# REVIEWS 
with tab2:
    st.header("⭐ Upload Reviews CSV")

    reviews_file = st.file_uploader(
        "Upload Reviews CSV",
        type=["csv"]
    )

    if reviews_file and st.button("Process Reviews"):
        with st.spinner("Processing reviews..."):
            response = requests.post(
                f"{BACKEND_URL}/process-reviews",
                files={"file": reviews_file}
            )

        data = response.json()
        st.success(f"Processed {data['total']} reviews")

        for item in data["results"]:
            with st.expander(
                f"{item['review']['customer_name']} - Rating {item['review']['rating']}"
            ):
                st.json(item)
