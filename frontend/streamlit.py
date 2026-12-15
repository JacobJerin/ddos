import streamlit as st
import requests

st.title("DDoS Detection System")

BACKEND_URL = "http://backend:8000"

st.subheader("Enter Network Traffic Features")

features = st.text_input(
    "Enter feature values separated by commas",
    "1,2,3,4"
)

if st.button("Predict"):
    try:
        values = [float(x.strip()) for x in features.split(",")]

        response = requests.post(
            f"{BACKEND_URL}/predict",
            json={"features": values}
        )

        response.raise_for_status()

        result = response.json()

        st.success(f"Prediction: {result['prediction']}")

    except requests.RequestException as e:
        st.error(f"Backend connection error: {e}")
    except ValueError:
        st.error("Please enter valid numeric feature values.")
