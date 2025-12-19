import streamlit as st
import pandas as pd
from numpy.random import default_rng as rng

# --- การตั้งค่าหน้าเว็บเพื่อความสวยงาม ---
st.set_page_config(page_title="Mini Project #5 - Clickcamp 16", layout="wide")

st.title("🚀 Mini Project #5: Build a Website")
st.subheader("Clickcamp 16 - Mahidol University")

# --- ส่วนที่ 1: การแสดงข้อความและรับ Input (จากภาพต้นฉบับ) ---
with st.expander("👤 ข้อมูลส่วนตัว"):
    name = st.text_input("What is your name?")
    if name:
        st.write(f"### Hello {name}!")
    
    if st.button("Click me"):
        st.balloons()
        st.write("You clicked me! 🎉")

# --- ส่วนที่ 2: กราฟชุดแรก (Static/Random ตามในภาพ) ---
st.divider()
st.header("📈 กราฟแสดงผลชุดที่ 1 (Random Data)")
df_graph = pd.DataFrame(rng(0).standard_normal((20, 3)), columns=["a", "b", "c"])

col_a, col_b = st.columns(2)
with col_a:
    st.bar_chart(df_graph)
with col_b:
    st.line_chart(df_graph)

# --- ส่วนที่ 3: ระบบอัปโหลดไฟล์และพล็อตกราฟเพิ่มอีก 2 กราฟ ---
st.divider()
st.header("📂 ส่วนอัปโหลดไฟล์และวิเคราะห์ข้อมูล")
file = st.file_uploader("Upload a CSV file for more charts")

if file:
    # อ่านข้อมูลจากไฟล์ที่อัปโหลด
    df_upload = pd.read_csv(file)
    st.success("อัปโหลดสำเร็จ! นี่คือข้อมูลของคุณ:")
    st.dataframe(df_upload, use_container_width=True)

    # กรองเฉพาะคอลัมน์ที่เป็นตัวเลขเพื่อนำมาทำกราฟ
    numeric_cols = df_upload.select_dtypes(include=['number']).columns

    if len(numeric_cols) >= 1:
        st.subheader("📊 กราฟเพิ่มเติมจากไฟล์ที่คุณอัปโหลด")
        
        # แบ่งคอลัมน์สำหรับกราฟใหม่ 2 กราฟ
        col_new1, col_new2 = st.columns(2)
        
        with col_new1:
            st.write("#### 3. กราฟพื้นที่ (Area Chart)")
            st.area_chart(df_upload[numeric_cols]) # กราฟเพิ่มที่ 1
            
        with col_new2:
            st.write("#### 4. กราฟเส้นแบบเลือกข้อมูล (Line Chart)")
            st.line_chart(df_upload[numeric_cols]) # กราฟเพิ่มที่ 2
    else:
        st.error("ไฟล์ที่คุณอัปโหลดไม่มีข้อมูลตัวเลขที่สามารถนำมาทำกราฟได้")

# --- ส่วนที่ 4: การจัด Layout และ Container (ตามในภาพ) ---
st.divider()
with st.container(border=True):
    col1, col2, col3 = st.columns(3)
    with col1:
        st.header("Column 1")
        st.write("Hello column 1")
    with col2:
        st.header("Column 2")
        option = st.selectbox("Major you like?", ['CO', 'CI'])
    with col3:
        st.header("Column 3")
        st.write(f"You selected: {option}")

st.write("---")
st.caption("Developed for Clickcamp 16 @ Mahidol University")