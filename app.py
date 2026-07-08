import streamlit as st
import plotly.express as px
import pandas as pd
from datetime import datetime
import os

from utils.detector import detect_attack
from reports.pdf_report import generate_pdf

# ---------------------------------------
# Page Configuration
# ---------------------------------------
st.set_page_config(
    page_title="SOCSense",
    page_icon="🛡️",
    layout="wide"
)

# ---------------------------------------
# Create History Folder if Missing
# ---------------------------------------
os.makedirs("history", exist_ok=True)

history_file = "history/analysis_history.csv"

if not os.path.exists(history_file):
    pd.DataFrame(
        columns=["Time", "Attack", "Severity", "Confidence"]
    ).to_csv(history_file, index=False)

# ---------------------------------------
# Sidebar
# ---------------------------------------
st.sidebar.title("🛡️ SOCSense")
st.sidebar.write("AI-Powered Security Assistant")
st.sidebar.write("Version 2.0")
st.sidebar.divider()
st.sidebar.success("Neural Network Model")
st.sidebar.write("Developed for NVIDIA AI/ML Internship")

# ---------------------------------------
# Main Title
# ---------------------------------------
st.title("🛡️ SOCSense")
st.subheader("AI-Powered Security Log Analyzer")
st.write("Analyze cybersecurity logs using an Artificial Neural Network.")

st.divider()

# ---------------------------------------
# Upload Section
# ---------------------------------------
st.header("📂 Upload Security Log")

uploaded_file = st.file_uploader(
    "Choose a log file",
    type=["txt", "log", "csv"]
)

st.write("### OR")

log_text = st.text_area(
    "📝 Paste Security Log",
    height=200
)

st.divider()

# ---------------------------------------
# Analyze Button
# ---------------------------------------
analyze = st.button("🔍 Analyze Log", use_container_width=True)

# ---------------------------------------
# Analyze
# ---------------------------------------
if analyze:

    if uploaded_file is None and log_text.strip() == "":
        st.warning("⚠️ Please upload a log file or paste a security log.")

    else:

        # Read uploaded file
        if uploaded_file is not None:
            log_data = uploaded_file.read().decode("utf-8")
        else:
            log_data = log_text

        # AI Prediction
        attack_type, severity, explanation, recommendations, confidence = detect_attack(log_data)

        # ---------------------------------------
        # Save Analysis History
        # ---------------------------------------
        new_entry = pd.DataFrame({
            "Time": [datetime.now().strftime("%d-%m-%Y %H:%M:%S")],
            "Attack": [attack_type],
            "Severity": [severity],
            "Confidence": [round(confidence, 2)]
        })

        history = pd.read_csv(history_file)
        history = pd.concat([history, new_entry], ignore_index=True)
        history.to_csv(history_file, index=False)

        st.success("✅ Log analyzed successfully!")

        # ---------------------------------------
        # Dashboard
        # ---------------------------------------
        st.header("📈 Dashboard")

        c1, c2, c3, c4 = st.columns(4)

        with c1:
            st.metric("📄 Total Logs", len(history))

        with c2:
            st.metric("🚨 Threats", len(history))

        with c3:
            st.metric("⚠️ Severity", severity)

        with c4:
            st.metric("🤖 AI Confidence", f"{confidence:.2f}%")

        st.divider()

        # ---------------------------------------
        # Analysis Result
        # ---------------------------------------
        st.header("📊 Analysis Result")

        st.write(f"### 🛡️ Attack Type: **{attack_type}**")

        if severity == "Low":
            st.success(f"Severity: {severity}")
        elif severity == "Medium":
            st.warning(f"Severity: {severity}")
        elif severity == "High":
            st.error(f"Severity: {severity}")
        else:
            st.error(f"Severity: {severity}")

        st.subheader("📖 Explanation")
        st.write(explanation)

        st.subheader("✅ Recommendations")

        for item in recommendations:
            st.write(f"• {item}")

        st.divider()

        # ---------------------------------------
        # Charts
        # ---------------------------------------
        st.header("📊 Threat Analytics")

        left, right = st.columns(2)

        with left:
            pie_data = pd.DataFrame({
                "Category": ["Threat", "Safe"],
                "Count": [1, 0]
            })

            pie = px.pie(
                pie_data,
                values="Count",
                names="Category",
                title="Threat Detection"
            )

            st.plotly_chart(pie, use_container_width=True)

        with right:
            severity_data = pd.DataFrame({
                "Severity": [severity],
                "Count": [1]
            })

            bar = px.bar(
                severity_data,
                x="Severity",
                y="Count",
                title="Severity Level"
            )

            st.plotly_chart(bar, use_container_width=True)

        st.divider()

        # ---------------------------------------
        # PDF Report
        # ---------------------------------------
        pdf_file = generate_pdf(
            attack_type,
            severity,
            confidence,
            explanation,
            recommendations
        )

        with open(pdf_file, "rb") as pdf:

            st.download_button(
                label="📄 Download Security Report",
                data=pdf,
                file_name="SOCSense_Report.pdf",
                mime="application/pdf",
                use_container_width=True
            )

        st.divider()

        # ---------------------------------------
        # Analysis History
        # ---------------------------------------
        st.header("📋 Analysis History")

        history = pd.read_csv(history_file)

        st.dataframe(history, use_container_width=True)