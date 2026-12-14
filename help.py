import os
import streamlit as st
import pandas as pd
import csv

st.title("Student HelpDesk")

# CSV file to store candidate details
FILE_NAME = "student_details.csv"

# Create CSV file if it does not exist
if not os.path.exists(FILE_NAME):
    df = pd.DataFrame(columns=[
        "Name",
        "Roll Number",
        "Branch",
        "Appointment Date",
        "Appointment Time",
        "Document"
    ])
    df.to_csv(FILE_NAME, index=False)


# Candidate details
name = st.text_input("Enter your name")
roll_no = st.text_input("Enter your rollno")

allotment = st.file_uploader(
    "Upload your documents:",
    type=["jpg", "jpeg", "docx", "pdf"]
)

branch = st.selectbox(
    "Select your branch:",
    ["Aiml", "csd", "computer science"]
)

appointment_date = st.date_input("Select your appointment date")
appointment_time = st.time_input("Select your time")


# Submit button
if st.button("Submit"):

    if name and roll_no and allotment:

        # Save uploaded document
        upload_folder = "uploaded_documents"
        os.makedirs(upload_folder, exist_ok=True)

        file_path = os.path.join(upload_folder, allotment.name)

        with open(file_path, "wb") as f:
            f.write(allotment.getbuffer())

        # Candidate details
        new_data = pd.DataFrame([{
            "Name": name,
            "Roll Number": roll_no,
            "Branch": branch,
            "Appointment Date": str(appointment_date),
            "Appointment Time": str(appointment_time),
            "Document": allotment.name
        }])

        # Save details in CSV
        new_data.to_csv(
            FILE_NAME,
            mode="a",
            header=False,
            index=False
        )

        st.success("Your details have been submitted successfully!")

        st.write("Name:", name)
        st.write("Roll No:", roll_no)
        st.write("Branch:", branch)
        st.write("Appointment Date:", appointment_date)
        st.write("Appointment Time:", appointment_time)
        st.write("Uploaded Document:", allotment.name)

    else:
        st.error("Please fill all the details")


# Sidebar
st.sidebar.image("fffff.jpg", width=300)

with st.sidebar.expander("Required documents to be submitted:"):
    st.write("""
    1. Allotment letter.
    2. Certificate verification proof letter with stamp.
    """)


# Admin View
with st.sidebar.expander("Admin View"):

    admin_password = st.text_input(
        "Admin Password:",
        type="password",
        key="admin_password"
    )

    if admin_password == "admin@123":

        st.success("Admin Login Successful!")

        # Read all candidate details
        candidates = pd.read_csv(FILE_NAME)

        st.subheader("All Candidate Submissions")

        if not candidates.empty:

            st.write("Total Candidates:", len(candidates))

            st.dataframe(
                candidates,
                use_container_width=True
            )

            st.download_button(
                "Download Candidate Details",
                candidates.to_csv(index=False),
                file_name="student_details.csv",
                mime="text/csv"
            )

        else:
            st.info("No submissions yet.")

    elif admin_password:
        st.error("Incorrect Admin Password")