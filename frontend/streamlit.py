import streamlit as st
import pandas as pd
import requests

st.title("DDoS Detection System")
st.subheader("Enter Network Traffic Features")

# Replace these with your actual 19 training feature names
feature_names = [
    "Destination Port",
    "Flow Duration",
    "Total Fwd Packets",
    "Total Backward Packets",
    "Total Length of Fwd Packets",
    "Total Length of Bwd Packets",
    "Flow Bytes/s",
    "Flow Packets/s",
    "Flow IAT Mean",
    "Packet Length Mean",
    "SYN Flag Count",
    "ACK Flag Count",
    "Fwd Packet Length Max",
    "Bwd Packet Length Max",
    "Fwd IAT Mean",
    "Bwd Packet Length Mean",
    "Fwd Header Length",
    "Bwd Header Length",
    "PSH Flag Count"
]

# Create an editable table
df = pd.DataFrame(
    [[0] * 19],
    columns=feature_names
)

st.write("### Network Traffic Feature Table")

edited_df = st.data_editor(
    df,
    use_container_width=True,
    hide_index=True,
    num_rows="fixed"
)

if st.button("Predict"):
    features = edited_df.iloc[0].tolist()

    response = requests.post(
        "http://backend:8000/predict",
        json={"features": features}
    )

    if response.status_code == 200:
        prediction = response.json()["prediction"]
        st.success(f"Prediction: {prediction}")
    else:
        st.error(response.text)