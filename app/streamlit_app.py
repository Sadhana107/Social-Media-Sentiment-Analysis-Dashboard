import streamlit as st
import pandas as pd
import plotly.express as px
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
import time

# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="BrandPulse AI",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================================================
# SENTIMENT ENGINE
# =========================================================

analyzer = SentimentIntensityAnalyzer()

TEXT_COLUMN_ALIASES = [
    "text",
    "Text",
    "tweet",
    "Tweet",
    "full_text",
    "Full Text",
    "content",
    "Content",
    "comment",
    "Comment",
    "review",
    "Review",
    "message",
    "Message",
    "caption",
    "Caption",
]


def find_text_column(df):

    exact_columns = set(df.columns)

    for column in TEXT_COLUMN_ALIASES:
        if column in exact_columns:
            return column

    normalized_columns = {
        str(column).strip().lower().replace(" ", "_"): column
        for column in df.columns
    }

    for column in TEXT_COLUMN_ALIASES:
        key = column.strip().lower().replace(" ", "_")
        if key in normalized_columns:
            return normalized_columns[key]

    return None

def predict_sentiment(text):

    score = analyzer.polarity_scores(str(text))
    compound = score["compound"]

    if compound >= 0.05:
        return "Positive", round(compound * 100, 2)

    elif compound <= -0.05:
        return "Negative", round(abs(compound) * 100, 2)

    else:
        return "Neutral", round((1 - abs(compound)) * 100, 2)

# =========================================================
# PREMIUM CSS
# =========================================================

st.markdown("""
<style>

/* =========================================================
GLOBAL
========================================================= */

html, body, [class*="css"] {
    font-family: 'Segoe UI', sans-serif;
}

.stApp {
    background:
    radial-gradient(circle at top left, rgba(37,99,235,0.15), transparent 25%),
    radial-gradient(circle at top right, rgba(124,58,237,0.15), transparent 25%),
    linear-gradient(135deg, #050816, #081120, #0B1120);

    color: white;
}

/* =========================================================
MAIN CONTAINER
========================================================= */

.block-container {
    padding-top: 1.5rem;
    padding-bottom: 2rem;
    padding-left: 2.5rem;
    padding-right: 2.5rem;
    max-width: 100%;
}

/* =========================================================
SIDEBAR
========================================================= */

section[data-testid="stSidebar"] {

    background:
    linear-gradient(
        180deg,
        #0B1120,
        #111827
    );

    border-right:
    1px solid rgba(255,255,255,0.08);
}

section[data-testid="stSidebar"] * {
    color: white !important;
}

.sidebar-logo {
    font-size: 38px;
    font-weight: 900;
    margin-bottom: 10px;
}

.sidebar-text {
    font-size: 18px;
    color: #CBD5E1;
    margin-bottom: 25px;
    line-height: 1.6;
}

.sidebar-divider {
    border-top: 1px solid rgba(255,255,255,0.08);
    margin-top: 20px;
    margin-bottom: 20px;
}

/* Sidebar dropdown */

div[data-baseweb="select"] > div {
    background-color: #111827 !important;
    border-radius: 14px !important;
    min-height: 55px !important;
    font-size: 20px !important;
}

/* =========================================================
HERO SECTION
========================================================= */

.hero {

    background:
    linear-gradient(
        135deg,
        rgba(37,99,235,0.95),
        rgba(124,58,237,0.95)
    );

    border-radius: 28px;

    padding: 45px 40px;

    position: relative;

    overflow: hidden;

    margin-bottom: 28px;

    box-shadow:
    0px 12px 40px rgba(0,0,0,0.35),
    0px 0px 60px rgba(124,58,237,0.18);
}

.hero::before {

    content: "";

    position: absolute;

    width: 320px;
    height: 320px;

    background:
    rgba(255,255,255,0.08);

    border-radius: 50%;

    top: -120px;
    right: -100px;
}

.hero-badge {

    display: inline-block;

    padding: 10px 22px;

    border-radius: 999px;

    background:
    rgba(255,255,255,0.14);

    backdrop-filter: blur(10px);

    border:
    1px solid rgba(255,255,255,0.15);

    font-size: 16px;

    font-weight: 600;

    margin-bottom: 20px;
}

.hero-title {

    font-size: 56px;

    font-weight: 900;

    line-height: 1.1;

    margin-bottom: 14px;

    color: white;
}

.hero-subtitle {

    font-size: 22px;

    line-height: 1.7;

    color: #E2E8F0;

    max-width: 1100px;
}

/* =========================================================
SECTION TITLES
========================================================= */

.section-title {

    font-size: 34px;

    font-weight: 800;

    margin-bottom: 8px;

    color: white;
}

.section-subtitle {

    font-size: 19px;

    color: #94A3B8;

    margin-bottom: 25px;
}

/* =========================================================
METRIC CARDS
========================================================= */

.metric-card {

    background:
    rgba(17,24,39,0.72);

    backdrop-filter: blur(18px);

    border:
    1px solid rgba(255,255,255,0.08);

    border-radius: 24px;

    padding: 26px;

    transition: all 0.3s ease;

    box-shadow:
    0px 8px 25px rgba(0,0,0,0.3);

    min-height: 165px;
}

.metric-card:hover {

    transform: translateY(-4px);

    box-shadow:
    0px 12px 35px rgba(124,58,237,0.22);
}

.metric-label {

    font-size: 20px;

    color: #CBD5E1;

    margin-bottom: 14px;

    font-weight: 600;
}

.metric-value {

    font-size: 46px;

    font-weight: 900;

    color: white;
}

/* =========================================================
UPLOAD CONTAINER
========================================================= */

.upload-container {

    background:
    rgba(17,24,39,0.68);

    border:
    2px dashed rgba(255,255,255,0.12);

    border-radius: 24px;

    padding: 30px;

    backdrop-filter: blur(16px);

    box-shadow:
    0px 8px 25px rgba(0,0,0,0.28);

    margin-bottom: 28px;
}

.upload-text {

    font-size: 20px;

    color: #CBD5E1;

    line-height: 1.7;

    margin-top: 10px;
}

/* =========================================================
BUTTONS
========================================================= */

.stButton > button {

    width: 100%;

    border-radius: 16px;

    border: none;

    padding: 15px 22px;

    font-size: 22px;

    font-weight: 700;

    color: white;

    background:
    linear-gradient(
        135deg,
        #2563EB,
        #7C3AED
    );

    box-shadow:
    0px 10px 25px rgba(37,99,235,0.35);

    transition: all 0.3s ease;
}

.stButton > button:hover {

    transform: translateY(-2px);

    box-shadow:
    0px 12px 30px rgba(124,58,237,0.4);
}

/* =========================================================
TEXT AREA
========================================================= */

textarea {

    font-size: 20px !important;

    border-radius: 18px !important;

    background-color: #111827 !important;

    color: white !important;

    border: 1px solid rgba(255,255,255,0.08) !important;
}

/* =========================================================
CHART CONTAINERS
========================================================= */

.chart-card {

    background:
    rgba(17,24,39,0.72);

    border:
    1px solid rgba(255,255,255,0.08);

    border-radius: 24px;

    padding: 18px;

    box-shadow:
    0px 8px 25px rgba(0,0,0,0.28);

    margin-bottom: 20px;
}

/* =========================================================
DATAFRAME
========================================================= */

[data-testid="stDataFrame"] {

    border-radius: 18px;

    overflow: hidden;

    border:
    1px solid rgba(255,255,255,0.08);
}

/* =========================================================
PLOTLY
========================================================= */

.js-plotly-plot {

    border-radius: 20px !important;

    overflow: hidden !important;
}

/* =========================================================
FOOTER
========================================================= */

.footer {

    margin-top: 50px;

    padding-top: 25px;

    border-top:
    1px solid rgba(255,255,255,0.08);

    text-align: center;

    color: #94A3B8;

    font-size: 17px;
}

/* =========================================================
RESPONSIVE
========================================================= */

@media screen and (max-width: 1200px) {

    .hero-title {
        font-size: 42px;
    }

    .hero-subtitle {
        font-size: 18px;
    }

    .metric-value {
        font-size: 34px;
    }
}

</style>
""", unsafe_allow_html=True)

# =========================================================
#SIDEBAR
# =========================================================

st.sidebar.markdown("""
<div class="sidebar-logo">
🚀 BrandPulse AI
</div>

<div class="sidebar-text">
Premium AI-powered sentiment intelligence platform for modern analytics and customer emotion tracking.
</div>

<div class="sidebar-divider"></div>
""", unsafe_allow_html=True)

mode = st.sidebar.selectbox(
    "Select Dashboard Mode",
    [
        "📊 CSV Analytics",
        "🧠 Single Prediction"
    ]
)

st.sidebar.markdown("""
<div class="sidebar-divider"></div>

### ✨ Platform Features

- AI Sentiment Detection
- NLP Intelligence
- Real-Time Predictions
- CSV Analytics
- KPI Dashboards
- Interactive Charts
- Downloadable Reports
""", unsafe_allow_html=True)

# =========================================================
#HERO SECTION
# =========================================================

st.markdown("""
<div class="hero">

<div class="hero-badge">
⚡ AI-Powered Sentiment Intelligence
</div>

<div class="hero-title">
BrandPulse AI
</div>

<div class="hero-subtitle">
Transform customer feedback into actionable AI-driven insights using advanced sentiment analytics, real-time NLP intelligence, and interactive visual dashboards.
</div>

</div>
""", unsafe_allow_html=True)

# =========================================================
#SINGLE PREDICTION MODE
# =========================================================

if mode == "🧠 Single Prediction":

    st.markdown("""
    <div class="section-title">
    🧠 Live Sentiment Prediction
    </div>

    <div class="section-subtitle">
    Analyze tweets, reviews, feedback, and social comments instantly using AI-powered NLP sentiment analysis.
    </div>
    """, unsafe_allow_html=True)

    user_input = st.text_area(
        "Enter Social Media Comment",
        height=180,
        placeholder="Type your customer review or social media comment here..."
    )

    if st.button("🚀 Analyze Sentiment"):

        with st.spinner("Analyzing with AI engine..."):
            time.sleep(1)

        prediction, confidence = predict_sentiment(user_input)

        if prediction == "Positive":
            st.success(f"😊 Sentiment: {prediction} • Confidence: {confidence}%")

        elif prediction == "Negative":
            st.error(f"😠 Sentiment: {prediction} • Confidence: {confidence}%")

        else:
            st.warning(f"😐 Sentiment: {prediction} • Confidence: {confidence}%")

# =========================================================
#CSV ANALYTICS MODE
# =========================================================

else:

    st.markdown("""
    <div class="section-title">
    📂 Upload Dataset
    </div>

    <div class="section-subtitle">
    Upload a CSV file containing social media comments for premium AI-powered sentiment analytics.
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="upload-container">

    <div style="font-size:42px;">
    📤
    </div>

    <div class="upload-text">
    Drag and drop your CSV dataset here or browse files manually.<br>
    Supported format: CSV • Optimized for customer reviews, tweets, and feedback datasets.
    </div>

    </div>
    """, unsafe_allow_html=True)

    uploaded_file = st.file_uploader(
        "Upload CSV File",
        type=["csv"]
    )

    if uploaded_file is not None:

        with st.spinner("Running AI analytics engine..."):
            time.sleep(1.5)

        df = pd.read_csv(uploaded_file)

        text_column = find_text_column(df)

        if text_column is None:
            st.error(
                "CSV needs a text column such as text, tweet, full_text, content, comment, review, message, or caption."
            )
            st.stop()

        predictions = []
        confidence_scores = []

        for text in df[text_column].fillna(""):

            sentiment, confidence = predict_sentiment(text)

            predictions.append(sentiment)
            confidence_scores.append(confidence)

        df["Predicted Sentiment"] = predictions
        df["AI Confidence"] = confidence_scores

        positive = (df["Predicted Sentiment"] == "Positive").sum()
        negative = (df["Predicted Sentiment"] == "Negative").sum()
        neutral = (df["Predicted Sentiment"] == "Neutral").sum()

        total = len(df)

        avg_confidence = round(
            df["AI Confidence"].mean(),
            1
        )

        # =========================================================
        # KPI SECTION
        # =========================================================

        c1, c2, c3, c4, c5 = st.columns(5)

        metrics = [
            ("📌 Total Reviews", total),
            ("😊 Positive", positive),
            ("😠 Negative", negative),
            ("😐 Neutral", neutral),
            ("⚡ AI Confidence", f"{avg_confidence}%")
        ]

        columns = [c1, c2, c3, c4, c5]

        for col, metric in zip(columns, metrics):

            label, value = metric

            with col:

                st.markdown(f"""
                <div class="metric-card">

                <div class="metric-label">
                {label}
                </div>

                <div class="metric-value">
                {value}
                </div>

                </div>
                """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        # =========================================================
        # CHARTS
        # =========================================================

        sentiment_counts = (
            df["Predicted Sentiment"]
            .value_counts()
            .reset_index()
        )

        sentiment_counts.columns = [
            "Sentiment",
            "Count"
        ]

        chart1, chart2 = st.columns(2)

        with chart1:

            st.markdown('<div class="chart-card">', unsafe_allow_html=True)

            pie_chart = px.pie(
                sentiment_counts,
                names="Sentiment",
                values="Count",
                hole=0.55,
                color_discrete_sequence=[
                    "#22C55E",
                    "#EF4444",
                    "#FACC15"
                ]
            )

            pie_chart.update_layout(
                title="📊 Sentiment Distribution",
                title_font_size=28,
                font_size=18,
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font_color="white",
                legend_font_size=16,
                margin=dict(
                    t=70,
                    b=20,
                    l=20,
                    r=20
                )
            )

            st.plotly_chart(
                pie_chart,
                use_container_width=True
            )

            st.markdown('</div>', unsafe_allow_html=True)

        with chart2:

            st.markdown('<div class="chart-card">', unsafe_allow_html=True)

            bar_chart = px.bar(
                sentiment_counts,
                x="Sentiment",
                y="Count",
                color="Sentiment",
                color_discrete_sequence=[
                    "#22C55E",
                    "#EF4444",
                    "#FACC15"
                ]
            )

            bar_chart.update_layout(
                title="📈 Sentiment Overview",
                title_font_size=28,
                font_size=18,
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font_color="white",
                showlegend=False,
                margin=dict(
                    t=70,
                    b=20,
                    l=20,
                    r=20
                )
            )

            st.plotly_chart(
                bar_chart,
                use_container_width=True
            )

            st.markdown('</div>', unsafe_allow_html=True)

        # =========================================================
        # TABLE
        # =========================================================

        st.markdown("""
        <div class="section-title">
        📋 Prediction Results
        </div>

        <div class="section-subtitle">
        Detailed AI-generated sentiment predictions and confidence analysis.
        </div>
        """, unsafe_allow_html=True)

        st.dataframe(
            df,
            use_container_width=True,
            height=520
        )

        # =========================================================
        # DOWNLOAD BUTTON
        # =========================================================

        csv = df.to_csv(index=False)

        st.download_button(
            label="⬇ Download Analytics Report",
            data=csv,
            file_name="brandpulse_ai_report.csv",
            mime="text/csv"
        )

# =========================================================
# FOOTER
# =========================================================

st.markdown("""
<div class="footer">
🚀 BrandPulse AI • Premium AI Sentiment Intelligence Dashboard
</div>
""", unsafe_allow_html=True)
