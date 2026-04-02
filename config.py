import os

import streamlit as st


GEMINI_API_KEY = st.secrets.get("GEMINI_API_KEY", os.getenv("GEMINI_API_KEY", ""))
GEMINI_MODEL = "gemini-2.5-flash"

APP_TITLE = "MindTrace"
APP_SUBTITLE = "Understand how your mind works. See where it leads."

TRAITS = [
    "decisiveness",
    "analytical",
    "adaptability",
    "social_style",
    "drive",
    "emotional_intensity",
    "emotional_expression",
]
