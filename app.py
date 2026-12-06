import streamlit as st
import numpy as np
from PIL import Image
import pickle
import os
import face_recognition

st.set_page_config(page_title="Police Face Search System", page_icon="🚨", layout="wide")

# ===== SIRF COLOR POLICE WALA, SYSTEM PURANA WALA =====
st.markdown("""
<style>
    .stApp { background-color: #0A1F44; }
    h1, h2, h3, p, label { color: white !important; }
    .big-title { font-size: 42px; font-weight: 900; color: white !important; text-align: center; margin: 0px; }
    .sub-title { font-size: 22px; font-weight: 700; color: #FFC300 !important; text-align: center; margin: 0px; }
    .stButton>button {
        background-color: #FFC300 !important;
        color: #0A1F44 !important;
        font-weight: bold;
        font-size: 18px;
        border-radius: 10px;
        width: 100%;
    }
</style>
""", unsafe_allow_html=True)

st.markdown('<p class="big-title">🚨 POLICE FACE SEARCH SYSTEM 🚨</p>', unsafe_allow_html=True)
st.markdown('<p class="sub-title">PUNJAB POLICE - LIAQUATPUR</p>', unsafe_allow_html=True)
st.markdown("<p style='text-align:center; color:white;'>Criminal / Missing Person Identification System</p>", unsafe_allow_html=True)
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

# ===== ADD NEW PERSON - PURANA WALA TARIQA =====
if menu == "➕ Add New Person":
    st.subheader("➕ Add New Person")
    name = st.text_input("Name")
    father = st.text_input("Father Name")
    cnic = st.text_input("CNIC / ID")
    crime = st.text_input("Crime / Detail")
    img = st.file_uploader("Upload Face Photo", type=["jpg","png","jpeg"])
    if img:
        st.image(img, width=300)
    if st.button("Save Person"):
        if name and img:
            image = face_recognition.load_image_file(img)
            encodings = face_recognition.face_encodings(image)
            if len(encodings) == 0:
                st.error("Is photo me face nazar nahi aaya! Saaf photo lagao.")
            else:
                db.append({"name": name, "father": father, "cnic": cnic, "crime": crime, "encoding": encodings[0], "image": Image.open(img)})
                save_db(db)
                st.success(f"{name} Save Ho Gaya! Face Scan Ho Gaya!")
        else:
            st.error("Name aur Photo Lazmi Hai!")

# ===== SEARCH FACE - PURANA WALA ASLI MATCHING =====
elif menu == "🔍 Search Face":
    st.subheader("🔍 Search Face")
    st.write("Yahan photo upload karein, system face match karke batayega ye kaun hai.")
    img = st.file_uploader("Upload Photo To Search", type=["jpg","png","jpeg"])
    if img:
        st.image(img, caption="Uploaded Photo", width=300)
        if st.button("Search Now"):
            if len(db) == 0:
                st.error("Database Khali Hai! Pehle Add New Person se banda add karo.")
            else:
                image = face_recognition.load_image_file(img)
                encodings = face_recognition.face_encodings(image)
                if len(encodings) == 0:
                    st.error("Is photo me face nahi mila!")
                else:
                    search_encoding = encodings[0]
                    known_encodings = [d["encoding"] for d in db]
                    matches = face_recognition.compare_faces(known_encodings, search_encoding, tolerance=0.6)
                    distances = face_recognition.face_distance(known_encodings, search_encoding)
                    best_index = np.argmin(distances)
                    if matches[best_index]:
                        data = db[best_index]
                        st.success("MATCH MIL GAYA!")
                        st.image(data["image"], caption=data["name"], width=300)
                        st.write(f"*Name:* {data['name']}")
                        st.write(f"*Father:* {data['father']}")
                        st.write(f"*CNIC:* {data['cnic']}")
                        st.write(f"*Detail:* {data['crime']}")
                        st.write(f"*Match %:* {round((1 - distances[best_index])*100, 2)}%")
                    else:
                        st.error("Koi Match Nahi Mila! Ye banda database me nahi hai.")

# ===== VIEW ALL =====
else:
    st.subheader("📋 All Saved Persons")
    st.write(f"Total Records: {len(db)}")
    if len(db) == 0:
        st.info("Abhi koi record nahi hai.")
    for data in db:
        st.image(data["image"], width=200)
        st.write(f"*Name:* {data['name']} | *Father:* {data['father']} | *CNIC:* {data['cnic']} | *Detail:* {data['crime']}")
        st.markdown("---")

st.markdown("---")
st.markdown("<p style='text-align:center; color:#FFC300;'>© Punjab Police - Made by Tariq Rao</p>", unsafe_allow_html=True)
