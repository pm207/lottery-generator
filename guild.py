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
    name_list = []
    for name, anzahl in tickets.items():
        name_list.extend([name] * anzahl)

    winner1 = random.choice(name_list)
    name_list = [name for name in name_list if name != winner1]

    winner2 = random.choice(name_list)
    name_list = [name for name in name_list if name != winner2]

    winner3 = random.choice(name_list)

    st.success(f"🎉 **Winners:** 🎉\n\n1️⃣ {winner1}\n2️⃣ {winner2}\n3️⃣ {winner3}")
else:

    st.info("Press the button above to draw winners.")
