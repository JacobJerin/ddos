
import streamlit as st
import pandas as pd
import pickle
import math
from pathlib import Path

# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="DDoS Detection System",
    page_icon="🛡️",
    layout="wide"
)

st.title("🛡️ DDoS Detection System")
st.subheader("Network Traffic Classification")

st.write(
    "Enter the 19 network traffic feature values "
    "in the table below and click Predict."
)

# --------------------------------
# LOAD MACHINE LEARNING MODEL
# --------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = BASE_DIR / "models" / "rf_model.pkl"


@st.cache_resource
def load_model():
    with open(MODEL_PATH, "rb") as file:
        return pickle.load(file)


try:
    model = load_model()
    
except Exception as e:
    st.error(f"Model loading failed: {e}")
    st.stop()


# --------------------------------
# FEATURE NAMES
# --------------------------------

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

# Use the model's actual feature names if available
if hasattr(model, "feature_names_in_"):
    feature_names = list(model.feature_names_in_)


# --------------------------------
# CHECK MODEL FEATURE COUNT
# --------------------------------

if model.n_features_in_ != len(feature_names):
    st.error(
        f"Feature mismatch! Model expects "
        f"{model.n_features_in_} features, "
        f"but the app has {len(feature_names)}."
    )
    st.stop()


# --------------------------------
# INPUT TABLE
# --------------------------------

st.write("### Enter Network Traffic Features")

df = pd.DataFrame({
    "Feature Name": feature_names,
    "Input Value": [0.0] * len(feature_names)
})

edited_df = st.data_editor(
    df,
    column_config={
        "Feature Name": st.column_config.TextColumn(
            "Feature Name",
            disabled=True
        ),
        "Input Value": st.column_config.NumberColumn(
            "Enter Value",
            required=True,
            default=0.0
        )
    },
    hide_index=True,
    num_rows="fixed",
    width="stretch"
)


# --------------------------------
# PREDICTION
# --------------------------------

if st.button("Predict", type="primary"):

    try:
        features = pd.to_numeric(
            edited_df["Input Value"],
            errors="coerce"
        )

        # Validate input values
        if features.isna().any():
            st.error("Please enter valid numbers in all fields.")

        elif any(
            not math.isfinite(float(x))
            for x in features
        ):
            st.error("Input values must be finite numbers.")

        else:
            input_df = pd.DataFrame(
                [features.astype(float).tolist()],
                columns=feature_names
            )

            prediction = model.predict(input_df)[0]

            st.success(f"Prediction: {prediction}")

    except Exception as e:
        st.error(f"Prediction failed: {e}")


# --------------------------------
# FOOTER
# --------------------------------

st.divider()

st.caption(
    "DDoS Detection System | Machine Learning Based Network Traffic Classification"
)
