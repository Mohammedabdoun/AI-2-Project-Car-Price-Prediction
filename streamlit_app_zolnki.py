import streamlit as st
import pandas as pd
import requests

API_BASE_URL = "http://127.0.0.1:8000"

# -------------------- Page setup --------------------
st.set_page_config(
    page_title="ZOLNKI CarPrice",
    page_icon="🚘",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# -------------------- Load form options --------------------
@st.cache_data(ttl=60)
def load_form_options():
    try:
        res = requests.get(f"{API_BASE_URL}/options", timeout=3)
        res.raise_for_status()
        return res.json(), True
    except Exception:
        df = pd.read_csv("cars_cleaned.csv")
        return {
            "min_year": int(df["year"].min()),
            "max_year": int(df["year"].max()),
            "min_mileage": int(df["odometer"].min()),
            "max_mileage": int(df["odometer"].max()),
            "manufacturers": sorted(df["manufacturer"].dropna().unique().tolist()),
            "conditions": sorted(df["condition"].dropna().unique().tolist()),
            "fuels": sorted(df["fuel"].dropna().unique().tolist()),
            "transmissions": sorted(df["transmission"].dropna().unique().tolist()),
            "drives": sorted(df["drive"].dropna().unique().tolist()),
            "types": sorted(df["type"].dropna().unique().tolist()),
        }, False

options, api_online = load_form_options()

# -------------------- Custom styling --------------------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    .stApp {
        background:
            radial-gradient(ellipse at 12% 15%, rgba(30, 65, 110, .34), transparent 38%),
            radial-gradient(ellipse at 88% 22%, rgba(220, 20, 50, .20), transparent 34%),
            radial-gradient(ellipse at 75% 90%, rgba(150, 10, 30, .16), transparent 32%),
            linear-gradient(135deg, #080b12 0%, #10131d 52%, #08090e 100%);
        color: #f7f8fb;
    }

    [data-testid="stHeader"] {
        background: rgba(0,0,0,0);
    }

    [data-testid="stToolbar"] { visibility: hidden; }

    .block-container {
        max-width: 1180px;
        padding-top: 1.5rem;
        padding-bottom: 3rem;
    }

    .brandbar {
        display: flex;
        align-items: center;
        justify-content: space-between;
        padding: 10px 4px 22px 4px;
        border-bottom: 1px solid rgba(255,255,255,.10);
        margin-bottom: 32px;
    }

    .brand {
        font-size: 1.55rem;
        font-weight: 800;
        letter-spacing: -0.6px;
        color: #f8fafc;
    }

    .brand span { color: #ef233c; }

    .nav-pill {
        color: #f3f4f6;
        background: rgba(239,35,60,.14);
        border: 1px solid rgba(239,35,60,.35);
        border-radius: 999px;
        padding: 8px 16px;
        font-size: .9rem;
    }

    .hero {
        text-align: center;
        padding: 4px 0 24px 0;
    }

    .hero h1 {
        font-size: clamp(2.3rem, 5vw, 4rem);
        font-weight: 800;
        letter-spacing: -1.5px;
        margin: 0;
        color: #f8fafc;
    }

    .hero h1 span { color: #ef233c; }

    .hero h2 {
        color: #d5d9e2;
        font-size: 1.55rem;
        font-weight: 500;
        margin: 4px 0 8px 0;
    }

    .hero p {
        color: #aab2c2;
        font-size: 1rem;
        margin: 0;
    }

    .hero-line {
        height: 4px;
        width: 76px;
        background: #ef233c;
        border-radius: 99px;
        margin: 18px auto 0 auto;
    }

    .form-card {
        background: linear-gradient(145deg, rgba(27,32,45,.96), rgba(12,14,21,.96));
        border: 1px solid rgba(255,255,255,.13);
        border-radius: 22px;
        padding: 24px 28px 12px 28px;
        box-shadow: 0 22px 65px rgba(0,0,0,.35);
    }

    .section-title {
        font-size: 1.35rem;
        font-weight: 700;
        color: #f8fafc;
        margin-bottom: 4px;
    }

    .section-subtitle {
        color: #aeb6c5;
        font-size: .92rem;
        margin-bottom: 18px;
    }

    label, .stMarkdown, p, span {
        color: inherit;
    }

    div[data-baseweb="select"] > div,
    div[data-testid="stNumberInput"] input {
        background-color: rgba(255,255,255,.055) !important;
        border: 1px solid rgba(255,255,255,.16) !important;
        border-radius: 10px !important;
        color: #f8fafc !important;
    }

    div[data-testid="stSlider"] [role="slider"] {
        background-color: #ef233c !important;
    }

    .stButton > button {
        background: linear-gradient(90deg, #e11d2e, #b90f22);
        color: white;
        border: 1px solid #ff3048;
        border-radius: 12px;
        font-weight: 700;
        min-height: 48px;
        transition: .2s ease;
        box-shadow: 0 8px 24px rgba(225,29,46,.22);
    }

    .stButton > button:hover {
        background: linear-gradient(90deg, #f32940, #cf142b);
        border-color: #ff5365;
        transform: translateY(-1px);
    }

    .result-card {
        background: linear-gradient(110deg, rgba(225,29,46,.22), rgba(225,29,46,.07));
        border: 1px solid rgba(239,35,60,.75);
        border-radius: 16px;
        padding: 20px 24px;
        margin-top: 20px;
    }

    .result-label {
        color: #f4cbd0;
        font-size: 1rem;
        margin-bottom: 4px;
    }

    .result-price {
        color: #ffffff;
        font-size: clamp(2rem, 4vw, 3rem);
        font-weight: 800;
        letter-spacing: -1px;
    }

    .footnote {
        color: #9ca3af;
        text-align: center;
        font-size: .85rem;
        margin-top: 12px;
    }

    .feature-row {
        display: flex;
        justify-content: center;
        flex-wrap: wrap;
        gap: 10px;
        margin: 20px 0 0 0;
    }

    .feature {
        color: #cbd5e1;
        background: rgba(255,255,255,.045);
        border: 1px solid rgba(255,255,255,.09);
        padding: 7px 13px;
        border-radius: 999px;
        font-size: .8rem;
    }

    hr { border-color: rgba(255,255,255,.10); }

    @media (max-width: 700px) {
        .form-card { padding: 18px 14px 10px 14px; }
        .brand { font-size: 1.2rem; }
        .hero h2 { font-size: 1.2rem; }
    }
    </style>
    """,
    unsafe_allow_html=True
)

# -------------------- Header --------------------
st.markdown(
    """
    <div class="brandbar">
        <div class="brand">〰 ZOLNKI <span>CarPrice</span></div>
        <div class="nav-pill">🚘 &nbsp; AI Price Prediction</div>
    </div>

    <div class="hero">
        <h1>ZOLNKI <span>CarPrice</span></h1>
        <h2>Used Car Price Prediction</h2>
        <p>Estimate a vehicle's value with machine learning.</p>
        <div class="hero-line"></div>
        <div class="feature-row">
            <div class="feature">⚡ ML-powered estimate</div>
            <div class="feature">📊 Data-driven prediction</div>
            <div class="feature">💵 USD pricing</div>
        </div>
    </div>
    """,
    unsafe_allow_html=True
)

if not api_online:
    st.warning("Backend API is currently unreachable at http://127.0.0.1:8000. Start FastAPI with: uvicorn backend:app --reload")

# -------------------- Prediction form --------------------
st.markdown('<div class="form-card">', unsafe_allow_html=True)
st.markdown('<div class="section-title">🚗 &nbsp; Car Details</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="section-subtitle">Enter the vehicle specifications below to estimate its price.</div>',
    unsafe_allow_html=True
)

col1, col2 = st.columns(2, gap="large")

min_year = int(options["min_year"])
max_year = int(options["max_year"])
min_mileage = int(options["min_mileage"])
max_mileage = int(options["max_mileage"])

with col1:
    manufacturer = st.selectbox(
        "Car Manufacturer",
        options["manufacturers"]
    )

    year = st.slider(
        "Manufacturing Year",
        min_year,
        max_year,
        min(2018, max_year)
    )

    condition = st.selectbox(
        "Condition",
        options["conditions"]
    )

    fuel = st.selectbox(
        "Fuel Type",
        options["fuels"]
    )

with col2:
    odometer = st.number_input(
        "Mileage (miles)",
        min_value=min_mileage,
        max_value=max_mileage,
        value=min(50000, max_mileage),
        step=5000
    )

    transmission = st.selectbox(
        "Transmission",
        options["transmissions"]
    )

    drive = st.selectbox(
        "Drive Type",
        options["drives"]
    )

    car_type = st.selectbox(
        "Vehicle Type",
        options["types"]
    )

st.markdown("---")
button_col1, button_col2, button_col3 = st.columns([1, 2, 1])

with button_col2:
    predict_clicked = st.button("⚡  Predict Price", type="primary", use_container_width=True)

if predict_clicked:
    payload = {
        "year": int(year),
        "manufacturer": manufacturer,
        "condition": condition,
        "fuel": fuel,
        "odometer": float(odometer),
        "transmission": transmission,
        "drive": drive,
        "type": car_type,
    }

    try:
        response = requests.post(
            f"{API_BASE_URL}/predict",
            json=payload,
            timeout=10
        )
        response.raise_for_status()
        data = response.json()
        prediction = float(data["predicted_price"])

        st.markdown(
            f"""
            <div class="result-card">
                <div class="result-label">Estimated Car Price</div>
                <div class="result-price">${prediction:,.2f}</div>
            </div>
            <div class="footnote">
                ℹ️ This estimate is generated by our Machine Learning model via FastAPI backend
                based on the vehicle specifications you entered. It is not a guaranteed market price.
            </div>
            """,
            unsafe_allow_html=True
        )
    except requests.exceptions.RequestException as e:
        st.error(f"Could not connect to backend API: {e}")
    except Exception as e:
        st.error(f"Prediction failed: {e}")

st.markdown("</div>", unsafe_allow_html=True)

st.markdown(
    '<div class="footnote">ZOLNKI CarPrice · Machine Learning Project · Prices shown in USD</div>',
    unsafe_allow_html=True
)
