
import streamlit as st

# 1. ตั้งค่าหน้าเพจ (ชื่อเว็บ และไอคอน)
st.set_page_config(page_title="AI CFO by ทีมของเรา", page_icon="📊", layout="centered")

# 2. ส่วนหัวของแอปพลิเคชัน
st.title("🤖 AI CFO: ผู้ช่วยการเงินส่วนตัว")
st.subheader("จดบัญชีรายรับ-รายจ่าย ง่ายๆ แค่พูดหรือส่งสลิป!")
st.divider() # ขีดเส้นคั่น

# 3. ส่วนที่ 1: รับข้อมูลด้วยเสียง (Voice Input)
st.write("### 🎙️ 1. บันทึกด้วยเสียง")
st.caption("ลองกดปุ่มไมค์แล้วพูด เช่น 'ขายข้าวกล่อง 150 บาท ซื้อหมู 50 บาท'")
audio_value = st.audio_input("กดไมค์เพื่อพูดเลยครับ")

if audio_value is not None:
    # ถ้ามีการอัดเสียง ระบบจะขึ้นกล่องข้อความสีเขียว
    st.success("✅ ระบบได้รับเสียงของคุณแล้ว! (เดี๋ยวเราจะเชื่อม AI เพื่อแยกแยะคำพูดใน Phase ถัดไป)")

st.divider()

# 4. ส่วนที่ 2: สแกนสลิปโอนเงิน (Image Input)
st.write("### 🧾 2. สแกนสลิปโอนเงิน")
uploaded_file = st.file_uploader("อัปโหลดรูปภาพสลิปที่นี่", type=['png', 'jpg', 'jpeg'])

if uploaded_file is not None:
    # ถ้ามีการอัปโหลดรูป ระบบจะโชว์รูปให้ดูและขึ้นกล่องข้อความสีเขียว
    st.image(uploaded_file, caption="รูปสลิปที่อัปโหลด", width=300)
    st.success("✅ อัปโหลดสลิปเรียบร้อย! (เดี๋ยวเราจะเชื่อม AI ให้อ่านตัวเลขใน Phase ถัดไป)")

