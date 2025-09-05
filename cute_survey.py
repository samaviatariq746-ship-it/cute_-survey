# cute_survey.py
# 💖 Cute Best Friend / Crush Survey 💖

import streamlit as st

# ---- Page Setup ----
st.set_page_config(page_title="Tiny Heart Survey 💖", page_icon="💖", layout="centered")

# ---- CSS for Cute Design ----
page_bg = """
<style>
[data-testid="stAppViewContainer"] {
    background-color: #ffe6f0;
    background-image: url("https://i.ibb.co/rF6ZLRm/hearts.gif");
    background-size: cover;
    background-repeat: no-repeat;
    background-attachment: fixed;
}
h1 {
    color: #ff3385;
    text-align: center;
    font-family: "Comic Sans MS", cursive, sans-serif;
}
h2, h3 {
    color: #ff4d94;
    text-align: center;
}
p {
    text-align: center;
    font-size: 18px;
}
</style>
"""
st.markdown(page_bg, unsafe_allow_html=True)

# ---- Title ----
st.markdown("<h1>💖 Tiny Heart Survey 💖</h1>", unsafe_allow_html=True)
st.write("Answer honestly... no skipping 😏")

# ---- Questions ----
questions = [
    "Do you think I deserve an award for being the cutest person in your life? 🏆😊",
    "Would you share your fries with me even if you were super hungry? 🍟😏",
    "If I text you random memes at 2 AM, would you still reply? 📱🌙",
    "Do you have other best friends besides me? 👀",
    "Final Question: Do you love me? 💖 (only Yes option 😏)"
]

# ---- Survey ----
answers = {}
for i, q in enumerate(questions, start=1):
    if i < len(questions):
        answers[q] = st.radio(
            f"**Q{i}. {q}**",
            options=["Yes ✅", "No ❌"],
            index=None,
            key=f"q{i}"
        )
    else:
        answers[q] = st.radio(
            f"**Q{i}. {q}**",
            options=["Yes 💖 (of course)"],
            index=0,
            key=f"q{i}"
        )

# ---- Submit Button ----
if st.button("Submit Survey 💌"):
    yes_count = sum(1 for a in answers.values() if "Yes" in str(a))
    total = len(answers)

    st.success(f"You said YES {yes_count}/{total} times! 🥳")

    st.markdown(
        """
        <h2>💕 Result 💕</h2>
        <p>My heart is officially stolen now 😍</p>
        <p>Thanks for making me smile, bestie... or maybe more than bestie? 😏💖</p>
        """,
        unsafe_allow_html=True,
    )

    with st.expander("📋 See Your Answers"):
        for i, (q, a) in enumerate(answers.items(), start=1):
            st.write(f"**Q{i}.** {q}")
            st.write(f"→ *{a}*")
