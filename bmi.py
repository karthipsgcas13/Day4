import streamlit as st

#create a BMI calculator

weight = st.number_input("Enter your weight in kg", min_value=0.0, step=0.1)
height = st.number_input("Enter your height in meters", min_value=0.0, step=0.01)

if st.button("Calculate BMI"):
    if height <= 0:
        st.warning("Please enter a valid height")
    else:
        bmi = round(weight / (height ** 2),2)
        st.write(f"Your BMI is: {bmi:.2f}")
        if bmi < 18.5:
            st.info("You are underweight")
        elif 18.5 <= bmi < 24.9:
            st.info("You have a normal weight")
        elif 25 <= bmi < 29.9:
            st.info("You are overweight")
        else:
            st.info("You are obese")