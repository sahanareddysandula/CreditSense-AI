import streamlit as st
import re
from pypdf import PdfReader

# ==============================
# PDF TEXT EXTRACTION
# ==============================

def extract_text_from_pdf(file):

    reader = PdfReader(file)
    text = ""

    for page in reader.pages:
        try:
            text += page.extract_text()
        except:
            pass

    return text


# ==============================
# FINANCIAL SIGNAL EXTRACTION
# ==============================

def extract_financial_signals(text):

    signals = {
        "revenue_mentions": len(re.findall(r"revenue", text.lower())),
        "profit_mentions": len(re.findall(r"profit", text.lower())),
        "debt_mentions": len(re.findall(r"debt", text.lower())),
        "loss_mentions": len(re.findall(r"loss", text.lower()))
    }

    return signals


# ==============================
# RISK ANALYSIS
# ==============================

def calculate_risk_score(text, signals):

    risk_score = 40

    risk_words = [
        "fraud",
        "bankruptcy",
        "default",
        "lawsuit",
        "investigation",
        "scam"
    ]

    for word in risk_words:
        if word in text.lower():
            risk_score += 15

    if signals["loss_mentions"] > 3:
        risk_score += 10

    if signals["debt_mentions"] > 5:
        risk_score += 10

    if signals["profit_mentions"] > signals["loss_mentions"]:
        risk_score -= 10

    return max(0, min(risk_score, 100))


# ==============================
# CREDIT DECISION LOGIC
# ==============================

def generate_credit_decision(signals, risk_score):

    if risk_score < 40:
        decision = "APPROVE"
        loan_amount = "₹5,000,000"
        interest_rate = "9%"
        tenure = "5 years"

    elif risk_score < 70:
        decision = "APPROVE WITH CONDITIONS"
        loan_amount = "₹2,000,000"
        interest_rate = "12%"
        tenure = "3 years"

    else:
        decision = "REJECT"
        loan_amount = "Not Recommended"
        interest_rate = "-"
        tenure = "-"

    report = f"""
CREDIT APPRAISAL MEMO

Financial Indicators:
Revenue mentions: {signals['revenue_mentions']}
Profit mentions: {signals['profit_mentions']}
Debt mentions: {signals['debt_mentions']}
Loss mentions: {signals['loss_mentions']}

Risk Score: {risk_score}/100

Loan Decision: {decision}

Recommended Loan Amount: {loan_amount}
Interest Rate: {interest_rate}
Repayment Tenure: {tenure}

Risk Assessment:
The decision is based on financial indicators detected in the uploaded document and the calculated risk score.
"""

    return report


# ==============================
# STREAMLIT UI
# ==============================

st.title("AI Credit Decision Engine")

st.write("Upload a company financial document to evaluate credit risk.")

pdf_file = st.file_uploader("Upload Financial Report", type="pdf")

if st.button("Analyze Credit Risk"):

    if pdf_file is None:
        st.error("Please upload a PDF file")

    else:

        text = extract_text_from_pdf(pdf_file)

        signals = extract_financial_signals(text)

        risk_score = calculate_risk_score(text, signals)

        report = generate_credit_decision(signals, risk_score)

        st.subheader("Risk Score")
        st.progress(risk_score / 100)
        st.write(risk_score)

        st.subheader("Financial Signals")
        st.write(signals)

        st.subheader("Credit Decision Report")
        st.text(report)