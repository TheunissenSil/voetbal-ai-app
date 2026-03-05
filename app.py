import streamlit as st

st.set_page_config(page_title="Voetbal AI", layout="wide")

st.title("⚽ Voetbal Uitslagen Voorspeller")
st.sidebar.success("Menu")

st.write("Welkom! Dit wordt de basis van je AI-applicatie.")

# Test input
team = st.text_input("Welk team wil je analyseren?", "Ajax")
st.write(f"Systeem wordt voorbereid voor: {team}")