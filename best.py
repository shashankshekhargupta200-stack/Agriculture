import streamlit as st
from PIL import Image
import random
import time

# --- 1. PAGE CONFIGURATION ---
st.set_page_config(
    page_title="Anyapurna 1.0: Purvanchal AI",
    page_icon="🌾",
    layout="centered"
)

# --- 2. SIDEBAR: INPUT ARCHITECTURE ---
st.sidebar.title("Anyapurna 1.0")
st.sidebar.info("AI-Driven Yield & Risk Predictor for Purvanchal")

districts = ["Varanasi", "Gorakhpur", "Azamgarh", "Deoria", "Ghazipur", "Ballia"]
crops = ["Wheat", "Rice", "Barley", "Mustard"]
months = ["October", "November", "December", "January"]

selected_district = st.sidebar.selectbox("📍 Select District", districts)
selected_crop = st.sidebar.selectbox("🌾 Select Crop", crops)
selected_month = st.sidebar.selectbox("📅 Sowing Month", months)

# --- 3. BACKEND INTEGRATION HOOK ---
def predict_yield(d, c, m):
    # This simulates the AI thinking time
    time.sleep(1) 
    base_yield = {"Wheat": 4.2, "Rice": 3.8, "Barley": 3.0, "Mustard": 2.5}
    return base_yield.get(c, 3.0) + random.uniform(-0.5, 0.5)

# --- 4. MAIN INTERFACE ---
st.title("🌾 Purvanchal Crop Intelligence")
st.write(f"Analyzing data for **{selected_district}**...")

with st.spinner('Calculating regional yield estimates...'):
    yield_result = predict_yield(selected_district, selected_crop, selected_month)

st.subheader("Regional Yield Prediction")
st.metric(label=f"Predicted {selected_crop} Yield", value=f"{yield_result} Tons/Ha")

# --- 5. REGIONAL RISK LOGIC ---
st.divider()
st.subheader("⚠️ Regional Risk & Actionable Advice")

if selected_crop == "Wheat" and selected_month == "November":
    st.error("**Risk Detected: Yellow Rust**")
    
    try:
        # Note: Place an image named 'yellow_rust.jpg' in your folder for this to work
        img = Image.open("yellow_rust.jpg")
        img.thumbnail((500, 500)) 
        st.image(img, caption="Visual signs of Yellow Rust")
    except:
        st.info("💡 Pro-tip: Connect a 'yellow_rust.jpg' file to show visual identifiers.")

    # FIX: Cleaned expander without citation tags
    with st.expander("✅ See Instant DIY Remedies"):
        st.write("- Use resistant varieties optimized for Eastern UP.")
        st.write("- Monitor field moisture levels daily.")
        st.write("- Apply recommended fungicide if spots appear.")

# --- 6. SUPPORT ---
st.divider()
st.link_button("📞 Contact Govt Kisan Helpline", "https://upag.up.gov.in")