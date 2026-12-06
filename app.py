import streamlit as st
from PIL import Image
import pickle
import os

st.set_page_config(page_title="Police Face Search System", page_icon="🚨", layout="wide")

st.markdown("""
<style>
    .stApp { background-color: #0A1F44; }
    h1, h2, h3, p, label { color: white !important; }
    .big-title { font-size: 42px; font-weight: 900; color: white !important; text-align: center; }
    .sub-title { font-size: 22px; font-weight: 700; color: #FFC300 !important; text-align: center; }
    .stButton>button { background-color: #FFC300 !important; color: #0A1F44 !important; font-weight: bold; font-size: 18px; border-radius: 10px; width: 100%; }
</style>
""", unsafe_allow_html=True)

st.markdown('<p class="big-title">🚨 POLICE FACE SEARCH SYSTEM 🚨</p>', unsafe_allow_html=True)
st.markdown('<p class="sub-title">PUNJAB POLICE - LIAQUATPUR</p>', unsafe_allow_html=True)
st.markdown("---")

DB_FILE = "database.pkl"

def load_db():
    if os.path.exists(DB_FILE):
        with open(DB_FILE, "rb") as f:
            return pickle.load(f)
    return []

def save_db(db):
    with open(DB_FILE, "wb") as f:
        pickle.dump(db, f)

db = load_db()
menu = st.selectbox("Select Option", ["🔍 Search Face", "➕ Add New Person", "📋 View All Records"])

if menu == "➕ Add New Person":
    st.subheader("➕ Add New Person")
    name = st.text_input("Name")
    father = st.text_input("Father Name")
    cnic = st.text_input("CNIC / ID")
    crime = st.text_input("Crime / Detail")
    img = st.file_uploader("Upload Face Photo", type=["jpg","png","jpeg"])
    if st.button("Save Person"):
        if name and img:
            db.append({"name": name, "father": father, "cnic": cnic, "crime": crime, "image": Image.open(img)})
            save_db(db)
            st.success(f"{name} Save Ho Gaya!")
        else:
            st.error("Name aur Photo Lazmi Hai!")

elif menu == "🔍 Search Face":
    st.subheader("🔍 Search Face")
    search_name = st.text_input("Naam Likho Jisko Dhundna Hai")
    img = st.file_uploader("Upload Photo To Search", type=["jpg","png","jpeg"])
    if img:
        st.image(img, width=300)
    if st.button("Search Now"):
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

else:
    st.subheader("📋 All Saved Persons")
    st.write(f"Total Records: {len(db)}")
    for data in db:
        st.image(data["image"], width=200)
        st.write(f"**Name:** {data['name']} | **Father:** {data['father']} | **CNIC:** {data['cnic']} | **Detail:** {data['crime']}")
        st.markdown("---")

st.markdown("---")
st.markdown("<p style='text-align:center; color:#FFC300;'>© Punjab Police - Made by Tariq Rao</p>", unsafe_allow_html=True)
