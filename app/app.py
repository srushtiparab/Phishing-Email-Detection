import streamlit as st
import joblib
import sys

sys.path.append("../src")

from preprocess import clean_text

model = joblib.load(
    "../models/phishing_model.pkl"
)

vectorizer = joblib.load(
    "../models/tfidf_vectorizer.pkl"
)

st.title(
    "Phishing Email Detector"
)

email_text = st.text_area(
    "Paste Email Content"
)

if st.button("Detect"):

    cleaned = clean_text(
        email_text
    )

    vector = vectorizer.transform(
        [cleaned]
    )

    prediction = model.predict(
        vector
    )[0]

    if prediction == 1:
        st.error(
            "⚠️ PHISHING EMAIL DETECTED"
        )
    else:
        st.success(
            "✅ SAFE EMAIL"
        )