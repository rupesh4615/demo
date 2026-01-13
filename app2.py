import streamlit as st 
import google.generativeai as genai

st.title("welcome to my streamlit app ")

user_input = st.text_input("ASK me Anything")

genai.configure(api_key="AIzaSyBQrV7ifU1x4DAs_geBORH4mHEnotywVkA")

model = genai.GenerativeModel("models/gemini-2.5-flash")

if user_input:
    response = model.generate_content(user_input)
    st.write("response ",response.text)