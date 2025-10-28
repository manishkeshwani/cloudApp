import streamlit as st

# Title of the app
st.title("📝Feedback Form")

# Create a form
with st.form("user_form"):
    st.subheader("Enter your details")

    # Input fields
    name = st.text_input("Name")
    age = st.number_input("Age", min_value=1, max_value=120, step=1)
    email = st.text_input("Email")
    gender = st.radio("Gender", ["Male", "Female", "Other"])

    # Text area
    feedback = st.text_area("Feedback or Message")

    # Submit button
    submitted = st.form_submit_button("Submit")

# Display results after submission
if submitted:
    st.success("✅ Form submitted successfully!")
    st.write("**Name:**", name)
    st.write("**Age:**", age)
    st.write("**Email:**", email)
    st.write("**Gender:**", gender)
    st.write("**Feedback:**", feedback)