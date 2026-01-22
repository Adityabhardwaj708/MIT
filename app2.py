import streamlit as st
st.title("Kindly add city and age")
age = st.slider("Select your age", 1, 100)
city = st.selectbox("Select your city", ["Delhi", "Mumbai", "Dehradun", "Goa"])
if st.button("Submit"):
    st.write("age", age, "city", city)