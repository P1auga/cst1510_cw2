import pandas as pd
import streamlit as st

st.set_page_config(page_title="Students", page_icon="🎓")


# Caching matters because Streamlit re-runs the whole script on every widget
# change; without it the CSV would be re-read from disk each time.
@st.cache_data
def load_students(path):
    return pd.read_csv(path)


df = load_students("DATA/students.csv")

st.title("Student Data")
st.dataframe(df)

c1, c2, c3 = st.columns(3)
c1.metric("Students", len(df))
c2.metric("Average grade", round(df["Grade"].mean(), 1))
c3.metric("Average attendance", round(df["Attendance"].mean(), 1))
