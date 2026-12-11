
import streamlit as st

#backgroud should be shown
background_image = st.file_uploader("Upload a background image", type=["jpg", "png", "jpeg"])
st.title("My Streamlit App")
#ENTER THE NAME
name = st.text_input("Enter your name")
#ENTER THE AGE
age = st.number_input("Enter your age", min_value=0, max_value=120)
#In the gender by  DEFAULT IT SHOULD NOT SHOW MALE AS SELECTED -->user need to select from dropdown
Gender = st.selectbox("Select your gender", ["Male", "Female", "Other"], index=1)
DOB = st.date_input("Enter your date of birth")
Termsconditions = st.checkbox("I agree to the terms and conditions")    

if st.button("Submit"):
    if not name:
        st.warning("Please enter your name")
    elif not age:
        st.warning("Please enter your age")
    elif not Gender:
        st.warning("Please select your gender")
    elif not DOB:
        st.warning("Please enter your date of birth")
    elif not Termsconditions:
        st.warning("You must agree to the terms and conditions")
    else:
       
        st.success("Form submitted successfully!")
        image = st.file_uploader("Upload your image", type=["jpg", "png", "jpeg"])
        if image:
            st.image(image, caption="Uploaded Image", use_column_width=True)

#it should not select Male by default

