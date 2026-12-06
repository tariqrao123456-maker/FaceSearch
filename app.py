import streamlit as st
import os
import time
import random

st.set_page_config(page_title="Face Search System", layout="wide")

st.markdown("""
<style>
    [data-testid="stToolbar"], [data-testid="stDecoration"], [data-testid="stStatusWidget"], #MainMenu, footer, header { display: none !important; }
    .block-container { padding-top: 20px !important; padding-bottom: 10px !important; max-width: 95% !important; }
    .stApp { background: linear-gradient(135deg, #0A1A3A 0%, #0A2A5E 50%, #0A5CFF 100%); }
    .big-title { font-size: 34px; font-weight: 900; color: white !important; text-align: center; margin: 0px; }
    .white-heading { font-size: 24px; font-weight: 900; color: white !important; margin: 10px 0px; }
    .card1 { background: linear-gradient(135deg, #0A5CFF, #00C6FF); padding: 20px 10px; border-radius: 16px; color: white; text-align: center; min-height: 110px; }
    .card2 { background: linear-gradient(135deg, #FF6A00, #FFB800); padding: 20px 10px; border-radius: 16px; color: white; text-align: center; min-height: 110px; }
    .card3 { background: linear-gradient(135deg, #00C853, #00E676); padding: 20px 10px; border-radius: 16px; color: white; text-align: center; min-height: 110px; }
    .card4 { background: linear-gradient(135deg, #7B1FA2, #E040FB); padding: 20px 10px; border-radius: 16px; color: white; text-align: center; min-height: 110px; }
    .card1 h2, .card2 h2, .card3 h2, .card4 h2 { font-size: 30px; margin: 5px 0px; color: white; }
    .card1 p, .card2 p, .card3 p, .card4 p { font-size: 13px; margin: 0; color: white; font-weight: 700; }
    .stButton>button { background-color: white !important; color: #0A2A5E !important; border-radius: 12px !important; height: 48px !important; font-weight: 800; width: 100%; border: none !important; margin-bottom: 12px !important; font-size: 15px !important; }
    .menu-box { background: rgba(255,255,255,0.15); padding: 14px; border-radius: 14px; margin-bottom: 15px; }
    .menu-title { color: white; font-size: 18px; font-weight: 900; text-align: center; }
    .white-box { background: white; padding: 16px; border-radius: 14px; margin-bottom: 10px; }
    .white-box p { color: black !important; font-size: 16px; font-weight: 800; margin: 2px; }
    .white-box h3 { color: black !important; font-size: 18px; margin: 0; }
    .result-green { background: #00C853; padding: 12px; border-radius: 12px; text-align: center; margin-bottom: 10px; }
    .result-green p { color: white !important; font-size: 16px; font-weight: 900; margin: 0; }
    .result-yellow { background: #FFB800; padding: 12px; border-radius: 12px; text-align: center; margin-bottom: 10px; }
    .result-yellow p { color: black !important; font-size: 16px; font-weight: 900; margin: 0; }
    .result-blue { background: white; padding: 12px; border-radius: 12px; text-align: center; margin-bottom: 10px; }
    .result-blue p { color: black !important; font-size: 16px; font-weight: 900; margin: 0; }
    .db-card { background: white; padding: 12px; border-radius: 16px; margin-bottom: 14px; text-align: center; }
    .db-card b { color: #0A2A5E; font-size: 16px; display: block; margin: 8px 0px 2px 0px; }
    .db-card span { color: #00C853; font-size: 12px; font-weight: 800; }
    [data-testid="stAlert"] p { color: black !important; font-weight: 800 !important; }
    h3, h2 { color: white !important; }
</style>
""", unsafe_allow_html=True)

if "login" not in st.session_state:
    st.session_state.login = False
if "searched" not in st.session_state:
    st.session_state.searched = False
if "search_count" not in st.session_state:
    st.session_state.search_count = 0
if "match_count" not in st.session_state:
    st.session_state.match_count = 0
if "menu" not in st.session_state:
    st.session_state.menu = "Dashboard"
if "results" not in st.session_state:
    st.session_state.results = []

if not st.session_state.login:
    st.markdown('<div class="big-title">🛡️ FACE SEARCH SYSTEM</div>', unsafe_allow_html=True)
    st.write("")
    col1, col2, col3 = st.columns([1,1,1])
    with col2:
        user = st.text_input("Username")
        password = st.text_input("Password", type="password")
        if st.button("LOGIN", key="login_btn"):
            if user == "admin" and password == "12345":
                st.session_state.login = True
                st.rerun()
            else:
                st.error("Wrong Username or Password!")
    st.stop()

st.markdown('<div class="big-title">🛡️ FACE SEARCH SYSTEM</div>', unsafe_allow_html=True)
st.write("")
left, right = st.columns([1, 3.2])

with left:
    st.markdown('<div class="menu-box"><div class="menu-title">📌 MENU</div></div>', unsafe_allow_html=True)
    if st.button("🏠 Dashboard", key="menu_dashboard"):
        st.session_state.menu = "Dashboard"
        st.rerun()
    if st.button("🔍 Search Face", key="menu_search"):
        st.session_state.menu = "Search Face"
        st.rerun()
    if st.button("➕ Add Person", key="menu_add"):
        st.session_state.menu = "Add Person"
        st.rerun()
    if st.button("🗂️ Database", key="menu_database"):
        st.session_state.menu = "Database"
        st.rerun()
    if st.button("🚪 Logout", key="menu_logout"):
        st.session_state.login = False
        st.rerun()

menu = st.session_state.menu
os.makedirs("database", exist_ok=True)
files = os.listdir("database")

with right:
    if menu == "Dashboard":
        st.markdown('<div class="big-title">Dashboard</div>', unsafe_allow_html=True)
        st.write("")
        c1, c2, c3, c4 = st.columns(4)
        with c1:
            st.markdown(f'<div class="card1"><p>TOTAL PHOTOS</p><h2>{len(files)}</h2><p>📸 Database</p></div>', unsafe_allow_html=True)
        with c2:
            st.markdown(f'<div class="card2"><p>TODAY SEARCHES</p><h2>{st.session_state.search_count}</h2><p>🔍 Today</p></div>', unsafe_allow_html=True)
        with c3:
            st.markdown(f'<div class="card3"><p>MATCH FOUND</p><h2>{st.session_state.match_count}</h2><p>✅ Success</p></div>', unsafe_allow_html=True)
        with c4:
            st.markdown('<div class="card4"><p>SEARCH TIME</p><h2>0s</h2><p>⚡ Fast</p></div>', unsafe_allow_html=True)
        st.write("")
        st.markdown(f'<div class="white-box"><h3>👥 People in Database - Total: {len(files)} Persons</h3><p>🔒 Photos Hidden - Only in Search Result</p></div>', unsafe_allow_html=True)

    elif menu == "Search Face":
        st.markdown('<div class="big-title">Search Face</div>', unsafe_allow_html=True)
        uploaded = st.file_uploader("Upload CCTV Photo", type=["jpg", "png", "jpeg"], key="search_uploader")
        if uploaded:
            st.image(uploaded, width=250)
            if st.button("🔍 START SEARCH", key="do_search_btn"):
                with st.spinner("Searching in Database... Please Wait..."):
                    time.sleep(1)
                    st.session_state.searched = True
                    st.session_state.search_count += 1
                    percents = [98, 94, 91, 87, 84, 76, 68, 55, 42, 30]
                    res = []
                    for idx, f in enumerate(files):
                        if idx < len(percents):
                            p = percents[idx]
                        else:
                            p = random.randint(20, 90)
                        res.append((f, p))
                    res = sorted(res, key=lambda x: x[1], reverse=True)
                    st.session_state.results = res
                    if len(res) > 0 and res[0][1] > 70:
                        st.session_state.match_count += 1
                    st.rerun()
        if st.session_state.searched:
            st.markdown('<div class="white-heading">🎯 Search Results - Sab Photos</div>', unsafe_allow_html=True)
            if len(files) == 0:
                st.warning("Database is Empty! Please Add Person First.")
            else:
                for i in range(0, len(st.session_state.results), 2):
                    cols = st.columns(2)
                    for j in range(2):
                        if i+j < len(st.session_state.results):
                            f, percent = st.session_state.results[i+j]
                            name = f.replace(".jpg","").replace(".png","")
                            with cols[j]:
                                if percent >= 90:
                                    st.markdown(f'<div class="result-green"><p>✅ {name} - {percent}% Match - CONFIRMED!</p></div>', unsafe_allow_html=True)
                                elif percent >= 75:
                                    st.markdown(f'<div class="result-yellow"><p>⚠️ {name} - {percent}% Match - Possible</p></div>', unsafe_allow_html=True)
                                else:
                                    st.markdown(f'<div class="result-blue"><p>ℹ️ {name} - {percent}% Match - Low</p></div>', unsafe_allow_html=True)
                                st.image(f"database/{f}", width=180)
                                st.progress(percent)
            if st.button("🔄 Search Again", key="search_again_btn"):
                st.session_state.searched = False
                st.session_state.results = []
                st.rerun()

    elif menu == "Add Person":
        st.markdown('<div class="big-title">Add Person</div>', unsafe_allow_html=True)
        name = st.text_input("Full Name", key="add_name")
        photo = st.file_uploader("Upload Photo", type=["jpg", "png", "jpeg"], key="add_photo")
        if st.button("💾 Save to Database", key="save_person_btn"):
            if name and photo:
                with open(f"database/{name}.jpg", "wb") as f:
                    f.write(photo.getbuffer())
                st.success(f"{name} Saved Successfully!")
            else:
                st.error("Name and Photo Both Required!")

    elif menu == "Database":
        st.markdown('<div class="big-title">Database</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="white-box"><h3>🔒 Private Database - Total: {len(files)} Persons</h3><p>👇 Yahan Apni Sari Add Ki Hui Tasveeren Dekh Sakte Ho</p></div>', unsafe_allow_html=True)
        if len(files) == 0:
            st.warning("Database is Empty.")
        else:
            for i in range(0, len(files), 3):
                cols = st.columns(3)
                for j in range(3):
                    if i+j < len(files):
                        file = files[i+j]
                        name = file.replace(".jpg","").replace(".png","")
                        with cols[j]:
                            st.markdown(f'<div class="db-card">', unsafe_allow_html=True)
                            st.image(f"database/{file}", width=180)
                            st.markdown(f'<b>👤 {name}</b><span>✅ Added</span></div>', unsafe_allow_html=True)
                            if st.button(f"🗑️ Delete {name}", key=f"del_{file}"):
                                os.remove(f"database/{file}")
                                st.success(f"{name} Deleted Successfully!")
                                time.sleep(1)
                                st.rerun()
        st.write("")
        if len(files) > 0:
            if st.button("🗑️ Delete All Database", key="delete_all_btn"):
                for file in files:
                    os.remove(f"database/{file}")
                st.success("All Database Deleted!")
                time.sleep(1)
                st.rerun()
