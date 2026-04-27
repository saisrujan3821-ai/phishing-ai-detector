import streamlit as st
import requests

st.title("Phishing Email Detector AI")

st.write("Paste an email below to analyze risk using AI + rules.")

email = st.text_area("Enter Email")

if st.button("Analyze"):
    if email.strip() == "":
        st.warning("Please enter an email")
    else:
        response = requests.post(
            "http://127.0.0.1:8000/scan",
            json={"email": email}
        )

        result = response.json()

        st.subheader("Result")

        st.write("Rule Score:", result["rule_score"])
        st.write("AI Score:", result["ai_score"])
        st.write("Confidence:", result["confidence"])
        st.write("Final Score:", result["final_score"])

        if result["decision"] == "HIGH RISK":
            st.error("⚠️ HIGH RISK PHISHING EMAIL")
        elif result["decision"] == "MEDIUM RISK":
            st.warning("⚠️ MEDIUM RISK EMAIL")
        else:
            st.success("SAFE EMAIL")