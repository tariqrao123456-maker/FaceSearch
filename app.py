import streamlit as st
import os
import time
import random
import pickle
from PIL import Image

st.set_page_config(page_title="Face Search System", layout="wide")

st.markdown("""
<style>
[data-testid="stToolbar"], [data-testid="stDecoration"], [data-testid="stStatusWidget"], #MainMenu { display: none !important; }
.stApp { background: linear-gradient(135deg, #0A1A3A 0%, #0A2A5E 50%, #0A5CFF 100%); }
.block-container { padding-top: 20px !important; padding-bottom: 10px !important; max-width: 95% !important; }
.big-title { font-size: 34px; font-weight: 900; color: white !important; text-align: center; margin: 0px; }
.white-heading { font-size: 24px; font-weight: 900; color: white !important; margin: 10px 0px; }
.card1 { background: linear-gradient(135deg, #0A5CFF, #00C6FF); padding: 20px 10px; border-radius: 18px; text-align: center; color: white; }
.card2 { background: linear-gradient(135deg, #FF6A00, #FFB800); padding: 20px 10px; border-radius: 18px; text-align: center; color: white; }
.card3 { background: linear-gradient(135deg, #00C853, #00E676); padding: 20px 10px; border-radius: 18px; text-align: center; color: white; }
.card4 { background: linear-gradient(135deg, #7B1FA2, #E040FB); padding: 20px 10px; border-radius: 18px; text-align: center; color: white; }
.card1 h2, .card2 h2, .card3 h2, .card4 h2 { font-size: 30px; margin: 5px 0px; color: white; }
.card1 p, .card2 p, .card3 p, .card4 p { margin: 0px; color: white; font-weight: 600; }
.white-box { background: white; padding: 20px; border-radius: 15px; color: black !important; }
.white-box h3, .white-box p { color: black !important; }
.stButton>button { background: white !important; color: #0A1A3A !important; font-weight: 800 !important; border-radius: 10px !important; width: 100%; }
h1, h2, h3, p, label { color: white !important; }
</style>
""", unsafe_allow_html=True)

DB_FILE = "database.pkl"

def load_db():
    if os.path.exists(DB_FILE):
        try:
            with open(DB_FILE, "rb") as f:
                return pickle.load(f)
        except:
            return []
    return []

def save_db(db):
    with open(DB_FILE, "wb") as f:
        pickle.dump(db, f)

if "db" not in st.session_state:
    st.session_state.db = load_db()
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "role" not in st.session_state:
    st.session_state.role = ""
if "search_count" not in st.session_state:
    st.session_state.search_count = 0

db = st.session_state.db

# ===== LOGIN =====
if not st.session_state.logged_in:
    st.markdown("<p class='big-title'>🛡️ FACE SEARCH SYSTEM</p>", unsafe_allow_html=True)
    st.markdown("<p style='text-align:center; color:white;'>Punjab Police - Liaquatpur</p>", unsafe_allow_html=True)
    st.markdown("---")
    c1, c2, c3 = st.columns([1,2,1])
    with c2:
        st.markdown("<p class='white-heading'>🔐 Login</p>", unsafe_allow_html=True)
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        if st.button("Login"):
            if username == "tariq" and password == "admin123":
                st.session_state.logged_in = True
                st.session_state.role = "admin"
                st.rerun()
            elif username == "police" and password == "police123":
                st.session_state.logged_in = True
                st.session_state.role = "user"
                st.rerun()
            else:
                st.error("Galat Username ya Password!")
        st.info("Admin: tariq / admin123 | User: police / police123")
    st.stop()

# ===== TOP =====
st.markdown("<p class='big-title'>🛡️ FACE SEARCH SYSTEM</p>", unsafe_allow_html=True)
top1, top2 = st.columns([4,1])
with top2:
    st.write(f"Role: **{st.session_state.role.upper()}**")
    if st.button("🚪 Logout"):
        st.session_state.logged_in = False
        st.session_state.role = ""
        st.rerun()

# ===== MENU =====
if st.session_state.role == "admin":
    menu = st.sidebar.radio("📌 MENU", ["🏠 Dashboard", "🔍 Search Face", "➕ Add Person", "📁 Database"])
else:
    menu = st.sidebar.radio("📌 MENU", ["🏠 Dashboard", "🔍 Search Face"])

# ===== DASHBOARD =====
if menu == "🏠 Dashboard":
    st.markdown("<p class='white-heading'>Dashboard</p>", unsafe_allow_html=True)
    a,b,c,d = st.columns(4)
    with a:
        st.markdown(f"<div class='card1'><p>TOTAL PHOTOS</p><h2>{len(db)}</h2><p>📁 Database</p></div>", unsafe_allow_html=True)
    with b:
        st.markdown(f"<div class='card2'><p>TODAY SEARCHES</p><h2>{st.session_state.search_count}</h2><p>🔍 Today</p></div>", unsafe_allow_html=True)
    with c:
        st.markdown(f"<div class='card3'><p>MATCH FOUND</p><h2>0</h2><p>✅ Success</p></div>", unsafe_allow_html=True)
    with d:
        st.markdown(f"<div class='card4'><p>SEARCH TIME</p><h2>0s</h2><p>⚡ Fast</p></div>", unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown(f"<div class='white-box'><h3>👥 People in Database - Total: {len(db)} Persons</h3><p>🔒 Photos Hidden - Only in Search Result</p></div>", unsafe_allow_html=True)

# ===== SEARCH =====
elif menu == "🔍 Search Face":
    st.markdown("<p class='white-heading'>🔍 Search Face</p>", unsafe_allow_html=True)
    search_name = st.text_input("Naam Likho Jisko Dhundna Hai")
    img = st.file_uploader("Upload Photo To Search", type=["jpg","png","jpeg"])
    if img:
        st.image(img, width=300)
    if st.button("Search Now"):
        st.session_state.search_count += 1
        found = False
        for data in db:
            if search_name.lower() in data["name"].lower():
                st.success("MATCH MIL GAYA!")
                st.image(data["image"], width=300)
                st.write(f"**Name:** {data['name']}")
                st.write(f"**Father:** {data['father']}")
                st.write(f"**CNIC:** {data['cnic']}")
                st.write(f"**Detail:** {data['crime']}")
                found = True
        if not found:
            st.error("Koi Match Nahi Mila!")

# ===== ADD - SIRF ADMIN =====
elif menu == "➕ Add Person":
    st.markdown("<p class='white-heading'>➕ Add Person</p>", unsafe_allow_html=True)
    name = st.text_input("Name")
    father = st.text_input("Father Name")
    cnic = st.text_input("CNIC / ID")
    crime = st.text_input("Crime / Detail")
    img = st.file_uploader("Upload Face Photo", type=["jpg","png","jpeg"])
    if img:
        st.image(img, width=300)
    if st.button("Save Person"):
        if name and img:
            db.append({"name": name, "father": father, "cnic": cnic, "crime": crime, "image": Image.open(img)})
            save_db(db)
            st.success(f"{name} Save Ho Gaya!")
        else:
            st.error("Name aur Photo Lazmi Hai!")

# ===== DATABASE - SIRF ADMIN =====
elif menu == "📁 Database":
    st.markdown("<p class='white-heading'>📁 Database - Sirf Admin</p>", unsafe_allow_html=True)
    st.write(f"Total Records: {len(db)}")
    for i, data in enumerate(db):
        st.image(data["image"], width=200)
        st.write(f"**Name:** {data['name']} | **Father:** {data['father']} | **CNIC:** {data['cnic']} | **Detail:** {data['crime']}")
        if st.button(f"Delete {data['name']}", key=f"del_{i}"):
            db.pop(i)
            save_db(db)
            st.rerun()
        st.markdown("---")
