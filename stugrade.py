import streamlit as st
import pandas as pd

# Page title
st.set_page_config(page_title="Student Grade Manager", page_icon="🎓")

st.title("🎓 Student Grade Manager")

# Store student details
if "students" not in st.session_state:
    st.session_state.students = []

# Grade calculation
def calculate_grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 80:
        return "B"
    elif marks >= 70:
        return "C"
    elif marks >= 60:
        return "D"
    elif marks >= 50:
        return "E"
    else:
        return "F"

# Add student details
st.subheader("➕ Add Student")

with st.form("student_form", clear_on_submit=True):

    name = st.text_input("Student Name")

    marks = st.number_input(
        "Student Marks",
        min_value=0,
        max_value=100,
        step=1
    )

    submit = st.form_submit_button("Add Student")

    if submit:
        if name.strip() == "":
            st.warning("Please enter student name")
        else:
            grade = calculate_grade(marks)

            st.session_state.students.append({
                "Student Name": name,
                "Marks": marks,
                "Grade": grade
            })

            st.success("Student added successfully!")

# Display student table
st.subheader("📋 Student Details")

if st.session_state.students:

    df = pd.DataFrame(st.session_state.students)

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

    # Calculate statistics
    average = df["Marks"].mean()
    highest = df["Marks"].max()
    lowest = df["Marks"].min()

    st.subheader("📊 Student Performance")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Average Marks",
            f"{average:.2f}"
        )

    with col2:
        st.metric(
            "Highest Marks",
            highest
        )

    with col3:
        st.metric(
            "Lowest Marks",
            lowest
        )

else:
    st.info("No students added yet.")