import streamlit as st
import pandas as pd
import numpy as np
from numpy.random import default_rng as rng

# --- 1. Premium Theme & CSS (Blue-Purple Tone) ---
st.set_page_config(page_title="ClickCamp 16 | Mahidol x EGAT", layout="wide")

st.markdown("""
    <style>
    /* พื้นหลังไล่เฉดสีน้ำเงินเข้มไปม่วง */
    .stApp {
        background: linear-gradient(135deg, #001242 0%, #1e1b4b 50%, #4c1d95 100%);
        color: #ffffff;
    }
    
    /* การตกแต่งโลโก้จำลอง (Text Logo) */
    .logo-container {
        display: flex;
        gap: 20px;
        align-items: center;
        margin-bottom: 20px;
    }
    .brand-mu {
        color: #facc15; /* สีเหลืองทองมหิดล */
        font-weight: 800;
        border-left: 4px solid #facc15;
        padding-left: 10px;
        font-size: 20px;
    }
    .brand-click {
        color: #a78bfa; /* สีม่วงค่าย */
        font-weight: 800;
        font-size: 20px;
    }
    .brand-egat {
        color: #ffffff;
        background: rgba(255, 165, 0, 0.2); /* ส้มอ่อนแบบ EGAT */
        padding: 2px 10px;
        border-radius: 5px;
        font-size: 14px;
        border: 1px solid orange;
    }

    /* กล่องกราฟกระจกใส */
    div[data-testid="stVerticalBlock"] > div[style*="border"] {
        background: rgba(255, 255, 255, 0.05) !important;
        border: 1px solid rgba(167, 139, 250, 0.2) !important;
        border-radius: 20px !important;
        backdrop-filter: blur(10px);
    }

    /* หัวข้อไล่สี */
    h1 {
        background: linear-gradient(90deg, #60a5fa, #a78bfa);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 3rem !important;
    }
    </style>
    """, unsafe_allow_html=True)

# --- 2. Top Header (Logo Section) ---
# ออกแบบให้ดูเป็นสปอนเซอร์และแบรนด์ค่ายโดยไม่ต้องใช้ไฟล์รูป
st.markdown("""
    <div class="logo-container">
        <div class="brand-mu">MAHIDOL UNIVERSITY</div>
        <div class="brand-click">CLICKCAMP 16</div>
        <div class="brand-egat">SPONSORED BY EGAT</div>
    </div>
    """, unsafe_allow_html=True)

st.title("DATA INTELLIGENCE PLATFORM")
st.write("⚙️ Computer Engineering | Cognitive Intelligence System")

# --- 3. Authentication Section ---
st.divider()
with st.container():
    col_name, col_auth = st.columns([3, 1])
    user_name = col_name.text_input("ENTER OFFICIAL ACCESS NAME", placeholder="Username...")
    if col_auth.button("INITIALIZE"):
        st.balloons()
        st.toast(f"Welcome, {user_name}. Connection Secured.")

# --- 4. กราฟ 2 อันก่อนอัปโหลด (โชว์คู่กันทันที) ---
st.subheader("📊 Primary Data Monitoring")
df_init = pd.DataFrame(rng(0).standard_normal((20, 2)), columns=["Activity", "Bandwidth"])

c1, c2 = st.columns(2)
with c1:
    with st.container(border=True):
        st.markdown("🔹 **Activity Pulse**")
        st.line_chart(df_init["Activity"], color="#60a5fa") # สีน้ำเงิน
with c2:
    with st.container(border=True):
        st.markdown("💜 **Bandwidth Distribution**")
        st.bar_chart(df_init["Bandwidth"], color="#a78bfa") # สีม่วง

# --- 5. File Upload & Premium New Charts ---
st.divider()
st.subheader("📁 Centralized Data Vault")
uploaded_file = st.file_uploader("Upload CSV for advanced analytics", type=["csv"])

if uploaded_file:
    with st.status("Analyzing Data Structure...", expanded=False):
        df_up = pd.read_csv(uploaded_file)
        st.write("Calculating variances...")
    
    st.success("ANALYSIS READY")
    num_data = df_up.select_dtypes(include=[np.number])

    if not num_data.empty:
        st.markdown("### 📈 Visual Deep Dive")
        # โชว์กราฟใหม่ 2 อันพร้อมกัน
        cup1, cup2 = st.columns(2)
        with cup1:
            with st.container(border=True):
                st.write("🌊 **Area Landscape**")
                st.area_chart(num_data) # กราฟใหม่ 1
        with cup2:
            with st.container(border=True):
                st.write("✨ **Scatter Matrix**")
                st.scatter_chart(num_data) # กราฟใหม่ 2
                
        with st.expander("REVEAL DATA SOURCE"):
            st.dataframe(df_up, use_container_width=True)
    else:
        st.warning("No numeric metrics detected in the file.")

# --- 6. Executive Footer ---
st.divider()
f1, f2, f3 = st.columns(3)
with f1:
    st.metric("UNIVERSITY", "MAHIDOL", "Salaya")
with f2:
    st.selectbox("ACADEMIC STREAM", ["Computer Eng.", "AI & Robotics"])
with f3:
    st.metric("CAMP ID", "CC16", delta="LIVE", delta_color="normal")

st.markdown("<center style='opacity:0.4; font-size:10px; letter-spacing:3px; margin-top:50px;'>OFFICIAL PLATFORM FOR CLICKCAMP 16 x EGAT</center>", unsafe_allow_html=True)