import streamlit as st
import requests
from datetime import datetime
import pandas as pd
from streamlit_autorefresh import st_autorefresh

# --- CẤU HÌNH ---
URL_FB_BASE = "https://bangtinlop10a1-default-rtdb.asia-southeast1.firebasedatabase.app/"
MK_ADMIN = "123"

# Tự động làm mới trang mỗi 30 giây
st_autorefresh(interval=30000, key="datarefresh")

# --- CẤU HÌNH GIAO DIỆN ---
st.set_page_config(page_title="10A1 SMART BOARD", layout="wide", page_icon="✨")

st.markdown(f"""
    <style>
    .stApp {{ background-color: #F1F5F9; }}
    [data-testid="stSidebar"] {{ background-color: #0F172A !important; }}
    [data-testid="stSidebar"] * {{ color: #94A3B8 !important; }}
    .card {{
        background-color: white;
        padding: 20px;
        border-radius: 12px;
        border-left: 5px solid #38BDF8;
        box-shadow: 0 4px 6px -1px rgba(0,0,0,0.1);
        margin-bottom: 15px;
        color: #1E293B;
    }}
    .header-box {{
        background-color: #0F172A;
        padding: 15px;
        border-radius: 10px;
        color: #38BDF8;
        text-align: center;
        margin-bottom: 20px;
    }}
    .marquee-text {{
        background: #1E293B;
        color: #FDE047;
        padding: 10px;
        font-weight: bold;
        border-radius: 5px;
    }}
    </style>
""", unsafe_allow_html=True)

# --- HÀM XỬ LÝ DỮ LIỆU ---
def get_fb(path):
    try:
        res = requests.get(f"{URL_FB_BASE}{path}.json", timeout=10)
        return res.json() if res.status_code == 200 else {}
    except: return {}

def post_fb(path, data):
    try:
        requests.post(f"{URL_FB_BASE}{path}.json", json=data, timeout=10)
        return True
    except: return False

# --- SIDEBAR ---
with st.sidebar:
    st.markdown("<h2 style='color:#38BDF8;'>✨ 10A1 BOARD</h2>", unsafe_allow_html=True)
    menu = st.radio(
        "Menu điều hướng",
        ["📢 Thông Báo", "📅 Trực Nhật", "🕒 Thời Khóa Biểu", "🏆 Thành Tích", "⚙️ Quản Trị"]
    )
    st.divider()
    st.write(f"🕒 {datetime.now().strftime('%H:%M')} | 📅 {datetime.now().strftime('%d/%m/%Y')}")

# --- HEADER ---
st.markdown('<div class="header-box"><h1>✨ BẢNG TIN THÔNG MINH 10A1</h1></div>', unsafe_allow_html=True)
st.markdown('<div class="marquee-text"><marquee scrollamount="8">Chào mừng các bạn đến với Dashboard lớp 10A1 🌟</marquee></div>', unsafe_allow_html=True)
st.write("")

# --- NỘI DUNG ---
if menu == "📢 Thông Báo":
    st.subheader("📢 Thông báo mới nhất")
    data = get_fb("list_msg")
    if data and isinstance(data, dict):
        for key in reversed(list(data.keys())):
            item = data[key]
            st.markdown(f"""
                <div class="card">
                    <h3 style='margin:0;'>{item.get('title', 'Thông báo')}</h3>
                    <p style='font-size:16px;'>{item.get('content', '')}</p>
                    <small>👤 {item.get('author', 'Ban cán sự')} | ⏰ {item.get('time', '')}</small>
                </div>
            """, unsafe_allow_html=True)
    else:
        st.info("Chưa có thông báo nào hoặc đang tải...")

elif menu == "📅 Trực Nhật":
    st.subheader("📅 Lịch trực nhật")
    duty_data = {
        "Thứ": ["Hai", "Ba", "Tư", "Năm", "Sáu", "Bảy"],
        "Tổ": ["Tổ 1", "Tổ 2", "Tổ 3", "Tổ 4", "Tổ 1", "Tổ 2"],
        "Ghi chú": ["Quét lớp", "Lau bảng", "Tưới cây", "Đổ rác", "Quét lớp", "Tổng vệ sinh"]
    }
    st.table(pd.DataFrame(duty_data))

elif menu == "🕒 Thời Khóa Biểu":
    st.subheader("🕒 Thời khóa biểu")
    st.image("https://via.placeholder.com/800x400.png?text=TKB+10A1", use_container_width=True)

elif menu == "⚙️ Quản Trị":
    st.subheader("🔐 Đăng bài viết mới")
    pw = st.text_input("Nhập mã Admin", type="password")
    if pw == MK_ADMIN:
        with st.form("post_form", clear_on_submit=True):
            tieu_de = st.text_input("Tiêu đề")
            noi_dung = st.text_area("Nội dung")
            nguoi_dang = st.text_input("Người viết", value="Ban cán sự")
            submit = st.form_submit_button("Đăng bài")
            
            if submit and tieu_de and noi_dung:
                new_post = {
                    "title": tieu_de,
                    "content": noi_dung,
                    "author": nguoi_dang,
                    "time": datetime.now().strftime("%H:%M %d/%m/%Y")
                }
                if post_fb("list_msg", new_post):
                    st.success("Đã đăng bài thành công!")
                    time.sleep(1)
                    st.rerun()

st.markdown("<br><hr><center style='color:gray;'>Thiết kế bởi lớp 10A1</center>", unsafe_allow_html=True)
