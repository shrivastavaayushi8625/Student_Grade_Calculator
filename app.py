import streamlit as st
from grade_logic import calculate_result

st.set_page_config(page_title="Student Grade Calculator", layout="centered")

st.title(" Student Grade Calculator")

student_name = st.text_input("Enter Student Name")

num_subjects = st.number_input("Number of Subjects", min_value=1, max_value=10, value=5)

marks = []
for i in range(num_subjects):
    mark = st.number_input(f"Marks for Subject {i+1}", min_value=0, max_value=100)
    marks.append(mark)

if st.button("Calculate Result"):
    total, percentage, grade = calculate_result(marks)

    st.success(f" Student: {student_name}")
    st.write(f"Total Marks: **{total}**")
    st.write(f" Percentage: **{percentage:.2f}%**")
    st.write(f" Grade: **{grade}**")
