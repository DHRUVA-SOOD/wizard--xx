from pathlib import Path
import streamlit as st

st.set_page_config(page_title="Hexfall Spell Valley", layout="wide")
game = Path(__file__).with_name("Hexfall Spell Valley.html")
st.iframe(game, height=900)
