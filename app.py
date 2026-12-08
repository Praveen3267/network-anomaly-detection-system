
import streamlit as st
import pandas as pd
import joblib
import json

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Network Anomaly Detection",
    page_icon="🛡️",
    layout="wide"
)

# ==========================================
# 2. LOAD MODEL AND CONFIGURATION
# ==========================================

@st.cache_resource
def load_model():
    return joblib.load("network_anomaly_detection_model.pkl")


@st.cache_data
def load_config():
    with open("config.json", "r") as file:
        return json.load(file)


try:
    model = load_model()
    config = load_config()

except Exception as e:
    st.error(f"Unable to load model or configuration: {e}")
    st.stop()


FEATURE_COLUMNS = config["feature_columns"]
CATEGORICAL_COLUMNS = config["categorical_columns"]
NUMERIC_DEFAULTS = config["numeric_defaults"]
CATEGORICAL_DEFAULTS = config["categorical_defaults"]
CATEGORY_OPTIONS = config["category_options"]

# ==========================================
# 3. SELECT 10 USER INPUT FEATURES
# ==========================================

USER_INPUT_FEATURES = [
    "duration",
    "protocol_type",
    "service",
    "flag",
    "src_bytes",
    "dst_bytes",
    "count",
    "srv_count",
    "serror_rate",
    "rerror_rate"
]

# Check that all selected features exist
if not all(
    feature in FEATURE_COLUMNS
    for feature in USER_INPUT_FEATURES
):
    st.error("Selected input features do not match the model.")
    st.stop()


# ==========================================
# 4. HELPER FUNCTION
# ==========================================

def create_prediction_input(user_values):

    # Start with defaults for all 39 features
    complete_values = {}

    for feature in FEATURE_COLUMNS:

        if feature in CATEGORICAL_COLUMNS:
            complete_values[feature] = (
                CATEGORICAL_DEFAULTS[feature]
            )

        else:
            complete_values[feature] = (
                NUMERIC_DEFAULTS[feature]
            )

    # Replace the 10 defaults with user inputs
    complete_values.update(user_values)

    # Build DataFrame in original training column order
    input_df = pd.DataFrame(
        [complete_values],
        columns=FEATURE_COLUMNS
    )

    # Ensure numerical columns have numeric values
    for feature in NUMERIC_DEFAULTS:
        input_df[feature] = pd.to_numeric(
            input_df[feature],
            errors="raise"
        )

    return input_df


# ==========================================
# 5. APPLICATION HEADER
# ==========================================

st.title("🛡️ Network Anomaly Detection System")

st.write(
    """
    Detect potentially anomalous network traffic using
    a trained ExtraTreesClassifier machine learning model.

    Enter only 10 important network traffic features
    to receive a prediction.
    """
)

st.caption(
    "Machine Learning Model: ExtraTreesClassifier"
)

st.divider()


# ==========================================
# 6. SIDEBAR
# ==========================================

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Select Page",
    [
        "Network Prediction",
        "About Project"
    ]
)

st.sidebar.divider()

st.sidebar.metric(
    "Model Input Features",
    "39"
)

st.sidebar.metric(
    "User Input Features",
    "10"
)

st.sidebar.info(
    "The remaining 29 features are populated "
    "using training-data defaults."
)


# ==========================================
# 7. NETWORK PREDICTION PAGE
# ==========================================

if page == "Network Prediction":

    st.header("🔍 Network Traffic Prediction")

    st.write(
        "Enter the following 10 network traffic details."
    )

    user_values = {}

    with st.form("network_prediction_form"):

        st.subheader("Connection Information")

        col1, col2 = st.columns(2)

        with col1:

            user_values["duration"] = st.number_input(
                "Duration",
                min_value=0.0,
                value=0.0,
                help="Connection duration in seconds."
            )

            user_values["protocol_type"] = st.selectbox(
                "Protocol Type",
                options=CATEGORY_OPTIONS["protocol_type"]
            )

            user_values["service"] = st.selectbox(
                "Service",
                options=CATEGORY_OPTIONS["service"]
            )

            user_values["flag"] = st.selectbox(
                "Connection Flag",
                options=CATEGORY_OPTIONS["flag"]
            )

            user_values["src_bytes"] = st.number_input(
                "Source Bytes",
                min_value=0.0,
                value=1000.0,
                help="Bytes sent from source to destination."
            )

        with col2:

            user_values["dst_bytes"] = st.number_input(
                "Destination Bytes",
                min_value=0.0,
                value=500.0,
                help="Bytes sent from destination to source."
            )

            user_values["count"] = st.number_input(
                "Connection Count",
                min_value=0.0,
                value=float(NUMERIC_DEFAULTS["count"])
            )

            user_values["srv_count"] = st.number_input(
                "Service Count",
                min_value=0.0,
                value=float(NUMERIC_DEFAULTS["srv_count"])
            )

            user_values["serror_rate"] = st.number_input(
                "SYN Error Rate",
                min_value=0.0,
                max_value=1.0,
                value=float(NUMERIC_DEFAULTS["serror_rate"]),
                help="Expected range: 0 to 1."
            )

            user_values["rerror_rate"] = st.number_input(
                "Error Rate",
                min_value=0.0,
                max_value=1.0,
                value=float(NUMERIC_DEFAULTS["rerror_rate"]),
                help="Expected range: 0 to 1."
            )

        st.info(
            "Only 10 features are required. "
            "The remaining 29 features will use saved defaults."
        )

        submitted = st.form_submit_button(
            "🚀 Predict Network Traffic",
            use_container_width=True
        )


    # ======================================
    # 8. MODEL PREDICTION
    # ======================================

    if submitted:

        try:

            input_df = create_prediction_input(
                user_values
            )

            prediction = model.predict(input_df)[0]

            st.divider()

            st.header("📊 Prediction Result")

            if str(prediction).lower() == "anomaly":

                st.error(
                    "⚠️ Anomalous Network Traffic Detected"
                )

            elif str(prediction).lower() == "normal":

                st.success(
                    "✅ Normal Network Traffic"
                )

            else:

                st.info(
                    f"Predicted Class: {prediction}"
                )

            st.metric(
                "Predicted Class",
                str(prediction).upper()
            )

            # Prediction probabilities
            if hasattr(model, "predict_proba"):

                probabilities = model.predict_proba(
                    input_df
                )[0]

                st.subheader("Prediction Probabilities")

                probability_df = pd.DataFrame({
                    "Class": model.classes_,
                    "Probability": probabilities
                })

                st.bar_chart(
                    probability_df.set_index("Class")
                )

                for class_name, probability in zip(
                    model.classes_,
                    probabilities
                ):

                    st.write(
                        f"**{class_name}:** "
                        f"{probability:.2%}"
                    )

            # Display the 10 user inputs
            with st.expander("View your 10 input values"):

                st.dataframe(
                    pd.DataFrame([user_values]),
                    use_container_width=True
                )

            # Explain the default features
            with st.expander("View the 29 automatically filled features"):

                defaulted_features = [
                    feature
                    for feature in FEATURE_COLUMNS
                    if feature not in USER_INPUT_FEATURES
                ]

                defaults_df = pd.DataFrame({
                    "Feature": defaulted_features,
                    "Default Value": [
                        input_df.iloc[0][feature]
                        for feature in defaulted_features
                    ]
                })

                st.dataframe(
                    defaults_df,
                    use_container_width=True
                )

            st.warning(
                "Demonstration limitation: This prediction uses "
                "default values for 29 of the 39 model features. "
                "It may not represent the true network traffic "
                "classification. Use all 39 actual features for "
                "a fully informed prediction."
            )

        except Exception as e:

            st.error(
                f"Prediction failed: {e}"
            )


# ==========================================
# 9. ABOUT PROJECT PAGE
# ==========================================

elif page == "About Project":

    st.header("📌 About Network Anomaly Detection")

    st.write(
        """
        This project uses machine learning to classify
        network traffic into two categories:

        - Normal Network Traffic
        - Anomalous Network Traffic
        """
    )

    st.subheader("Model Information")

    col1, col2, col3 = st.columns(3)

    col1.metric("Algorithm", "ExtraTrees")
    col2.metric("Total Features", "39")
    col3.metric("User Inputs", "10")

    st.subheader("Model Performance")

    col1, col2 = st.columns(2)

    col1.metric("Test Accuracy", "99.76%")
    col2.metric("Weighted F1 Score", "99.76%")

    st.caption(
        "These metrics are from the previously evaluated "
        "test dataset. They are not guaranteed performance "
        "for predictions made using only 10 manually entered features."
    )

    st.subheader("Technologies Used")

    st.write(
        """
        - Python
        - Pandas and NumPy
        - Scikit-learn
        - ExtraTreesClassifier
        - Streamlit
        - Joblib
        """
    )


# ==========================================
# 10. FOOTER
# ==========================================

st.divider()

st.caption(
    "Network Anomaly Detection System | "
    "Python | Machine Learning | Streamlit"
)
