import streamlit as st
import pandas as pd
import plotly.express as px
from st_aggrid import AgGrid, GridOptionsBuilder

from modules.chatbot import DocumentChatbot

from modules.compliance import ComplianceAssistant
from config import Config
from modules.parser import DocumentParser
from modules.detector import SensitiveDataDetector
from modules.classifier import RiskClassifier
from modules.redactor import DataRedactor

# ---------------------------------------------------
# PAGE CONFIG
# ---------------------------------------------------

st.set_page_config(
    page_title="AI Compliance Assistant",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------------------------------------------
# LOAD CSS
# ---------------------------------------------------

with open("assets/style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# ---------------------------------------------------
# HERO SECTION
# ---------------------------------------------------

st.markdown("""
<div class="hero">
<h1>🛡 AI Compliance & Sensitive Data Assistant</h1>

<p>
Upload any PDF, TXT or CSV document and automatically detect
sensitive information, classify risk, generate compliance reports
and chat with the document.
</p>

</div>
""", unsafe_allow_html=True)

# ---------------------------------------------------
# SIDEBAR
# ---------------------------------------------------

st.sidebar.image(
    "https://img.icons8.com/color/96/security-checked.png",
    width=70
)

st.sidebar.title("Document Upload")

uploaded_file = st.sidebar.file_uploader(

    "Upload PDF / TXT / CSV",

    type=Config.ALLOWED_EXTENSIONS

)

st.sidebar.markdown("---")

st.sidebar.success("Supported")

st.sidebar.write("✔ PDF")

st.sidebar.write("✔ TXT")

st.sidebar.write("✔ CSV")

# ---------------------------------------------------
# NO FILE
# ---------------------------------------------------

if uploaded_file is None:

    st.info("👈 Upload a document from the sidebar.")

    st.stop()

# ---------------------------------------------------
# MODULES
# ---------------------------------------------------

parser = DocumentParser()

detector = SensitiveDataDetector()

classifier = RiskClassifier()

redactor = DataRedactor()

# ---------------------------------------------------
# PIPELINE
# ---------------------------------------------------

text = parser.extract_text(uploaded_file)

detections = detector.detect(text)

risk = classifier.classify(detections)

masked = redactor.redact(detections)


chatbot = DocumentChatbot()

# ---------------------------------------------------
# DOCUMENT OVERVIEW
# ---------------------------------------------------

st.markdown(
    '<div class="section-title">📄 Document Overview</div>',
    unsafe_allow_html=True
)

c1, c2, c3 = st.columns(3)

with c1:

    st.markdown(f"""

<div class="metric-card">

<div class="metric-title">

Filename

</div>

<div class="metric-value">

{uploaded_file.name}

</div>

</div>

""", unsafe_allow_html=True)

with c2:

    st.markdown(f"""

<div class="metric-card">

<div class="metric-title">

File Type

</div>

<div class="metric-value">

{uploaded_file.type}

</div>

</div>

""", unsafe_allow_html=True)

with c3:

    size = round(uploaded_file.size / 1024,2)

    st.markdown(f"""

<div class="metric-card">

<div class="metric-title">

Size

</div>

<div class="metric-value">

{size} KB

</div>

</div>

""", unsafe_allow_html=True)

# ---------------------------------------------------
# RISK CARD
# ---------------------------------------------------

st.markdown(
    '<div class="section-title">🚨 Risk Assessment</div>',
    unsafe_allow_html=True
)

risk_level = risk["risk_level"]

score = risk["risk_score"]

if risk_level == "High":

    css = "risk-high"

    color = "🔴"

elif risk_level == "Medium":

    css = "risk-medium"

    color = "🟡"

else:

    css = "risk-low"

    color = "🟢"

st.markdown(f"""

<div class="metric-card {css}">

<h2>{color} {risk_level} Risk</h2>

<h1>{score}</h1>

</div>

""", unsafe_allow_html=True)

MAX_RISK_SCORE = 250
st.progress(min(score / MAX_RISK_SCORE, 1.0))


# =====================================================
# SENSITIVE DATA SUMMARY
# =====================================================

st.markdown(
    '<div class="section-title">📊 Sensitive Data Summary</div>',
    unsafe_allow_html=True
)

summary = []

for category, info in masked.items():

    summary.append({

        "Category": category.replace("_", " ").title(),

        "Count": info["count"]

    })

summary_df = pd.DataFrame(summary)

# -----------------------------------------------------

col1, col2 = st.columns([1.1,1])

# -----------------------------------------------------
# LEFT
# -----------------------------------------------------

with col1:

    cards = st.columns(3)

    icons = {

        "Emails":"📧",

        "Phones":"📱",

        "Pan Numbers":"🪪",

        "Aadhaar Numbers":"🆔",

        "Credit Cards":"💳",

        "Bank Accounts":"🏦",

        "Ifsc Codes":"🏛️",

        "Employee Ids":"👨‍💼",

        "Passwords":"🔑",

        "Api Keys":"🛡️",

        "Confidential Keywords":"📂"

    }

    i = 0

    for _, row in summary_df.iterrows():

        with cards[i % 3]:

            st.markdown(f"""

<div class="metric-card">

<div style="font-size:30px">

{icons.get(row['Category'],"📄")}

</div>

<div class="metric-title">

{row['Category']}

</div>

<div class="metric-value">

{row['Count']}

</div>

</div>

""", unsafe_allow_html=True)

        i += 1

# -----------------------------------------------------
# RIGHT
# -----------------------------------------------------

with col2:

    chart_df = summary_df.copy()

    chart_df = chart_df[chart_df["Count"] > 0]

    if len(chart_df):

        fig = px.pie(

            chart_df,

            names="Category",

            values="Count",

            hole=.65,

            title="Sensitive Data Distribution"

        )

        fig.update_layout(

            height=500,

            margin=dict(

                l=10,

                r=10,

                t=50,

                b=10

            )

        )

        st.plotly_chart(

            fig,

            use_container_width=True

        )

    else:

        st.success("No Sensitive Data Found")

# =====================================================
# RISK BREAKDOWN
# =====================================================

st.markdown(

'<div class="section-title">📋 Risk Breakdown</div>',

unsafe_allow_html=True

)

risk_df = pd.DataFrame(risk["breakdown"])

if not risk_df.empty:

    risk_df.columns = [

        "Category",

        "Count",

        "Risk Weight",

        "Score"

    ]

    gb = GridOptionsBuilder.from_dataframe(risk_df)

    gb.configure_default_column(

        filter=True,

        sortable=True,

        resizable=True

    )

    gb.configure_pagination()

    AgGrid(

        risk_df,

        gridOptions=gb.build(),

        height=250

    )

else:

    st.success("No Risk Detected")

# =====================================================
# MASKED DATA
# =====================================================

st.markdown(

'<div class="section-title">🔒 Masked Sensitive Data</div>',

unsafe_allow_html=True

)

rows = []

for category, info in masked.items():

    for value in info["values"]:

        rows.append({

            "Category": category.replace("_"," ").title(),

            "Masked Value": value

        })

masked_df = pd.DataFrame(rows)

if not masked_df.empty:

    gb = GridOptionsBuilder.from_dataframe(masked_df)

    gb.configure_default_column(

        sortable=True,

        filter=True,

        resizable=True

    )

    gb.configure_pagination()

    AgGrid(

        masked_df,

        gridOptions=gb.build(),

        height=350

    )

else:

    st.success("Nothing to Display")


from modules.compliance import ComplianceAssistant

#AI Compliance Report

st.markdown(
    '<div class="section-title">🤖 AI Compliance Report</div>',
    unsafe_allow_html=True
)

with st.spinner("Analyzing document with Gemini..."):

    assistant = ComplianceAssistant()

    report = assistant.generate(

        text,

        detections,

        risk["risk_level"]

    )

st.markdown(report)

# =====================================================
# DOWNLOAD COMPLIANCE REPORT
# =====================================================

st.download_button(
    label="📥 Download Compliance Report",
    data=report,
    file_name="Compliance_Report.md",
    mime="text/markdown",
    use_container_width=True
)

st.divider()

#Question Answering

st.markdown(
    '<div class="section-title">💬 Ask Questions About Your Document</div>',
    unsafe_allow_html=True
)

question = st.text_input(
    "Ask anything about the uploaded document",
    placeholder="Example: What sensitive data exists?"
)

if question:

    with st.spinner("Thinking..."):

        answer = chatbot.ask(
             text=text,
             question=question
       )

    st.success(answer)