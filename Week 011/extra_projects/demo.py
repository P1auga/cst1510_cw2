import streamlit as st

st.set_page_config(page_title="Demo", page_icon="🧪")

st.title("Streamlit Widgets Demo")
st.subheader("A quick tour of the core widgets")

name = st.text_input("Your name")
age = st.number_input("Your age", min_value=0, max_value=120, value=20)
course = st.selectbox("Course", ["Computer Science", "Data Science", "Cyber Security", "Mathematics"])
st.write(f"Name: {name or '-'} | Age: {age} | Course: {course}")

if st.button("Submit"):
    st.success(f"Hello {name or 'there'} - {age}, {course}")

col1, col2, col3 = st.columns(3)
col1.metric("Students", 25)
col2.metric("Average Grade", 74.6)
col3.metric("Average Attendance", 85.2)

st.sidebar.title("Sidebar")
st.sidebar.write("Controls and notes live here.")
st.sidebar.write(f"Selected course: {course}")
