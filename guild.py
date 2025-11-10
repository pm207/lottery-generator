import random
import streamlit as st

#ticket amount
tickets = {
    "m0neZero": 3,
    "tsukii": 10,
    "ToppleFrog": 1,
    "XbxReaper07": 1,
    "Astralis": 3,
    "Wallin": 4,
    "Clementine": 20,
    "Peter Kezia": 5,
    "CleanStorm": 2,
    "billy bush": 11,
    "Girthy Pepino": 20,
    "OSD": 20,
    "KAZ": 20,
    "Viator Sine Nomine": 30,
    "Youky": 1,
    "Arnold the wise": 200
}

st.set_page_config(page_title="Random Lottery Generator", page_icon="🎲", layout="centered")

st.title("🎲 Random Lottery Generator 🎲")

if st.button("Draw Winners 🎯"):
    namen_liste = []
    for name, anzahl in tickets.items():
        namen_liste.extend([name] * anzahl)

    gewinner1 = random.choice(namen_liste)
    namen_liste = [name for name in namen_liste if name != gewinner1]

    gewinner2 = random.choice(namen_liste)
    namen_liste = [name for name in namen_liste if name != gewinner2]

    gewinner3 = random.choice(namen_liste)

    st.success(f"🎉 **Winners:** 🎉\n\n1️⃣ {gewinner1}\n2️⃣ {gewinner2}\n3️⃣ {gewinner3}")
else:
    st.info("Press the button above to draw winners.")