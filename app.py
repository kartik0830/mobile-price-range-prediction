import streamlit as st
import pickle
import pandas as pd

# Load trained model

with open("model.pkl", "rb") as file:
    model = pickle.load(file)

with open("scaler.pkl", "rb") as file:
    scaler = pickle.load(file)


st.set_page_config(
    page_title="Smartphone Price Category Prediction",
    page_icon="📱",
    layout="wide"
)

st.title("📱 Smartphone Price Category Prediction")
st.write(
    "Predict whether a smartphone belongs to the Budget, Mid-Range, Premium, or Flagship category based on its specifications."
)

# -----------------------------
# Core Specifications
# -----------------------------
col1, col2 = st.columns(2)

with col1:
    st.subheader("⚙️ Core Specifications")

    battery_power = st.number_input(
        "Battery Power (mAh)",
        min_value=500,
        max_value=10000,
        value=5000
    )


    ram_gb = st.selectbox(
    "RAM (GB)",
    [1, 2, 3, 4]
    )

    ram = ram_gb * 1024

    int_memory = st.selectbox(
        "Internal Storage (GB)",
        [16, 32, 64, 128, 256, 512]
    )

    clock_speed = st.number_input(
        "Clock Speed (GHz)",
        min_value=0.5,
        max_value=5.0,
        value=2.5
    )

    n_cores = st.slider(
        "Number of CPU Cores",
        min_value=1,
        max_value=8,
        value=8
    )

    mobile_wt = st.number_input(
        "Mobile Weight (g)",
        min_value=80,
        max_value=300,
        value=180
    )

with col2:
    st.subheader("📷 Camera & Display")

    fc = st.number_input(
        "Front Camera (MP)",
        min_value=0,
        max_value=50,
        value=16
    )

    pc = st.number_input(
        "Primary Camera (MP)",
        min_value=0,
        max_value=200,
        value=50
    )

    px_height = st.number_input(
        "Pixel Height",
        min_value=0,
        max_value=4000,
        value=1920
    )

    px_width = st.number_input(
        "Pixel Width",
        min_value=0,
        max_value=4000,
        value=1080
    )

    sc_h = st.number_input(
        "Screen Height",
        min_value=5,
        max_value=25,
        value=16
    )

    sc_w = st.number_input(
        "Screen Width",
        min_value=1,
        max_value=20,
        value=8
    )

# -----------------------------
# Connectivity Features
# -----------------------------
st.subheader("📡 Connectivity Features")

c1, c2, c3 = st.columns(3)

with c1:
    blue = st.checkbox("Bluetooth", value=True)
    dual_sim = st.checkbox("Dual SIM", value=True)

with c2:
    three_g = st.checkbox("3G", value=True)
    four_g = st.checkbox("4G", value=True)

with c3:
    wifi = st.checkbox("WiFi", value=True)
    touch_screen = st.checkbox("Touch Screen", value=True)

# Hidden defaults
talk_time = 10
m_dep = 0.5

# -----------------------------
# Prediction
# -----------------------------
if st.button("🔍 Predict Smartphone Category"):

    input_data = pd.DataFrame([{
        'battery_power': battery_power,
        'blue': int(blue),
        'clock_speed': clock_speed,
        'dual_sim': int(dual_sim),
        'fc': fc,
        'four_g': int(four_g),
        'int_memory': int_memory,
        'm_dep': m_dep,
        'mobile_wt': mobile_wt,
        'n_cores': n_cores,
        'pc': pc,
        'px_height': px_height,
        'px_width': px_width,
        'ram': ram,
        'sc_h': sc_h,
        'sc_w': sc_w,
        'talk_time': talk_time,
        'three_g': int(three_g),
        'touch_screen': int(touch_screen),
        'wifi': int(wifi)
    }])


    input_scaled = scaler.transform(input_data)

    prediction = model.predict(input_scaled)[0]
    confidence = max(model.predict_proba(input_scaled)[0])

    categories = {
        0: "💰 Budget Smartphone",
        1: "📱 Mid-Range Smartphone",
        2: "🔥 Premium Smartphone",
        3: "👑 Flagship Smartphone"
    }

    st.success(f"Predicted Category: {categories[prediction]}")
    st.info(f"Confidence Score: {confidence:.2%}")

    if confidence > 0.90:
        st.success("✅ Model is highly confident about this prediction.")
    elif confidence > 0.75:
        st.warning("⚠️ Model is reasonably confident.")
    else:
        st.error("❌ Prediction confidence is low.")
