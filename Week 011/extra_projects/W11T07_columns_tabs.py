import pandas as pd
import streamlit as st

st.set_page_config(page_title="Students", page_icon="🎓")

df = pd.read_csv("DATA/students.csv")

st.title("Student Data")

c1, c2, c3 = st.columns(3)
c1.metric("Students", len(df))
c2.metric("Average grade", round(df["Grade"].mean(), 1))
c3.metric("Average attendance", round(df["Attendance"].mean(), 1))

tab_table, tab_charts = st.tabs(["Table", "Charts"])

with tab_table:
    st.dataframe(df)

with tab_charts:
    avg_by_course = df.groupby("Course")["Grade"].mean().round(1)
    st.bar_chart(avg_by_course)
