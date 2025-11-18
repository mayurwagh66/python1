import streamlit as st

# App title
st.title("🚀 Streamlit Demo App")

st.write("Welcome! Your Streamlit app is running successfully.")

# Simple input
name = st.text_input("Enter your name:")

# When user enters name
if name:
    st.success(f"Hello, {name}! Streamlit is working perfectly 🎉")

# Add a button
if st.button("Click me"):
    st.info("You clicked the button!")

# Add slider
age = st.slider("Select your age:", 1, 100, 18)
st.write(f"Your age is: {age}")

# Add checkbox
agree = st.checkbox("I agree to use Streamlit 😄")
if agree:
    st.write("Great! Let's build something amazing!")
