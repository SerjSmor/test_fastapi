import streamlit as st


input_text = st.text_input("Your name")
st.write(f"Your name: {input_text}")
clicked = st.button("Submit")
if clicked:
    st.title(f"Name: {input_text}")

arbitraty_click = st.button("Just click")
