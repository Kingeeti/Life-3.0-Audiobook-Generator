import streamlit as st
import os

st.set_page_config(page_title="Life 3.0 Audiobook", page_icon="🎧", layout="centered")

st.title("🎧 Life 3.0 Audiobook")
st.markdown("Listen to the audiobook generated with Coqui TTS.")

AUDIOBOOK_FILE = "life3.0_audiobook.wav"  

if not os.path.exists(AUDIOBOOK_FILE):
    st.error(f"Audiobook file not found: {AUDIOBOOK_FILE}")
    st.write("Current directory:", os.getcwd())
    st.write("Files here:", os.listdir("."))
else:
    with open(AUDIOBOOK_FILE, "rb") as f:
        audio_bytes = f.read()

    st.audio(audio_bytes, format="audio/wav")

    st.download_button(
        label="📥 Download Audiobook",
        data=audio_bytes,
        file_name="Life3.0_Audiobook.wav",
        mime="audio/wav"
    )

st.markdown("---")
st.caption("Made by Geeti hehe")