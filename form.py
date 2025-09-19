import streamlit as st
import pandas as pd
from datetime import datetime

st.set_page_config(page_title="Application Form", page_icon="📝")

st.title("📝 Application Form")

# session state for storing submitted applications
if "applications" not in st.session_state:
    st.session_state.applications = pd.DataFrame(columns=["Name", "Email", "Application Type", "Details", "Date Submitted"])

st.subheader("Fill in your application")

with st.form("application_form"):
    name = st.text_input("Full Name")
    email = st.text_input("Email")
    app_type = st.selectbox("Application Type", ["Job Application", "Leave Request", "Other"])
    details = st.text_area("Application Details")
    submitted = st.form_submit_button("Submit")

    if submitted:
        if name and email and details:
            new_row = {
                "Name": name,
                "Email": email,
                "Application Type": app_type,
                "Details": details,
                "Date Submitted": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            st.session_state.applications = pd.concat(
                [st.session_state.applications, pd.DataFrame([new_row])],
                ignore_index=True
            )
            st.success("✅ Application submitted!")
        else:
            st.error("Please fill in all required fields.")

st.write("### Submitted Applications")
st.dataframe(st.session_state.applications)

# Download all applications as CSV
csv = st.session_state.applications.to_csv(index=False).encode('utf-8')
st.download_button("Download All Applications (CSV)", data=csv, file_name="applications.csv", mime="text/csv")
