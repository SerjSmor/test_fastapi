import streamlit as st
import joblib

from app.consts import MODEL_PATH
import logging

@st.cache_resource
def load_model(path: str = MODEL_PATH):
    logging.info("Model loaded")
    model = joblib.load(path)
    return model

if __name__ == '__main__':
    model = load_model()
    model_input = st.number_input("Enter x")
    is_clicked = st.button("Submit")
    if is_clicked:
        prediction = model.predict([[model_input]])
        st.write(f"Prediction: {model_input}")