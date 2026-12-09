import os 
import streamlit as st
import pandas as pd 
import csv
st.title("student HelpDesk")
name=st.text_input("Enter your name")
roll_no=st.text_input("Enter your rollno")
allotment=st.file_uploader("upload your documents:",type=["jpg","jpeg","docx","pdf"])
branch=st.selectbox("select your branch:",["Aiml","csd","computer science"])
appointment_date=st.date_input("select your appointment date:")
appointment_time=st.time_input("select your time:")
if st.button("Submit"):
    if name and roll_no and allotment:
        st.write("Your detail has been submitted successfully")
        st.write("name:",name)
        st.write("rollno:",roll_no)
        st.write("branch:",branch)
        st.write("allotment:",allotment)
        st.write("appointment_date:",appointment_date)
        st.write("appointment_time:",appointment_time)
    else:
        st.error("please fill all the details")
st.sidebar.image("fffff.jpg",width=300)
with st.sidebar.expander("Required documents to be submitted:"):
    st.write("""
    1.allotment letter.
    2.Certificate verificatiopn proof letter with stamp
    """)
with st.sidebar.expander("Admin view"):
    admin_password=st.text_input("Admin Password:",type="password",key="admin_password")
    if admin_password == "admin@123":
        st.write("Details are updated")
    else:
        st.write("no submissions yet")



