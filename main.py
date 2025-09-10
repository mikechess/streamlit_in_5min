import streamlit as st

st.title("A Simple Streamlit App!")
st.header("Welcome")
st.write("This is a simple app that shows the usage of Streamlit.")

name=st.text_input("Enter your name:")
if name:
    st.success(f"Hello, {name}!\nHow are you?")
    
number = st.slider("Pick your age:", 0, 100)
st.write(f"Your age is {number}")

