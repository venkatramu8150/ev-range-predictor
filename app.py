import sys
from pathlib import Path
import streamlit as st

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "src"
sys.path.append(str(SRC))
from predict import predict_range  # noqa: E402

st.set_page_config(
    page_title="EV Range Predictor",
    page_icon=":material/electric_car:",
    layout="centered",
)

st.markdown(
    """
    <style>
    .block-container {
        max-width: 720px;
        padding-top: 2.5rem;
        padding-bottom: 2.5rem;
    }
    [data-testid="stAppDeployButton"],
    [data-testid="stMainMenu"] {
        display: none;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("EV Range Predictor")
st.write("Enter specs and hit **Predict**.")

vals = {}
with st.container(border=True):
    col1, col2 = st.columns(2)
    with col1:
        vals["battery_capacity_kWh"] = st.number_input(
            "Battery capacity (kWh)", min_value=10.0, max_value=150.0, value=50.0, step=0.1
        )
    with col2:
        vals["efficiency_wh_per_km"] = st.number_input(
            "Efficiency (Wh/km)", min_value=100.0, max_value=300.0, value=160.0, step=1.0
        )

    col3, col4 = st.columns(2)
    with col3:
        vals["top_speed_kmh"] = st.number_input(
            "Top speed (km/h)", min_value=80.0, max_value=300.0, value=180.0, step=1.0
        )
    with col4:
        vals["acceleration_0_100_s"] = st.number_input(
            "0–100 km/h (s)", min_value=2.5, max_value=20.0, value=8.5, step=0.1
        )

    col5, col6, col7 = st.columns(3)
    with col5:
        vals["length_mm"] = st.number_input(
            "Length (mm)", min_value=3000.0, max_value=5500.0, value=4300.0, step=10.0
        )
    with col6:
        vals["width_mm"] = st.number_input(
            "Width (mm)", min_value=1500.0, max_value=2200.0, value=1800.0, step=5.0
        )
    with col7:
        vals["height_mm"] = st.number_input(
            "Height (mm)", min_value=1400.0, max_value=2000.0, value=1600.0, step=5.0
        )

    predict_clicked = st.button("Predict", type="primary", width="stretch")

if predict_clicked:
    try:
        pred_km = predict_range(vals)
        st.success(f"**Estimated range:** ~{pred_km:.1f} km")
    except Exception as e:
        st.error(f"Error: {e}")
