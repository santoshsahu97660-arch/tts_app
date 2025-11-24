import streamlit as st
from gtts import gTTS
from io import BytesIO

st.set_page_config(page_title="Text to Speech App")

st.title("🗣️ Text to Speech App")
st.write("Text likho, language select karo aur **Generate** dabao.")

# Text input
text = st.text_area("Yaha text likho:", "Hello Santosh, kaise ho?")

# Language select
lang = st.selectbox(
    "Language choose karo:",
    options=["English (en)", "Hindi (hi)"],
    index=1
)

# Lang code nikaalo
if "en" in lang:
    lang_code = "en"
else:
    lang_code = "hi"

# Speed select (normal / slow)
speed = st.radio(
    "Voice speed choose karo:",
    options=["Normal", "Slow"],
    index=0,
    horizontal=True
)
slow_flag = True if speed == "Slow" else False

# Button
if st.button("🎧 Generate Voice"):
    if not text.strip():
        st.warning("Pehle kuch text likho.")
    else:
        try:
            # gTTS se audio banao
            tts = gTTS(text=text, lang=lang_code, slow=slow_flag)

            # Memory me audio save karo (BytesIO)
            mp3_fp = BytesIO()
            tts.write_to_fp(mp3_fp)
            mp3_fp.seek(0)
            audio_bytes = mp3_fp.getvalue()

            st.success("Voice ready hai! Neeche play ya download kar sakte ho.")

            # Audio player
            st.audio(audio_bytes, format="audio/mp3")

            # Download button
            st.download_button(
                label="⬇️ Download MP3",
                data=audio_bytes,
                file_name="speech.mp3",
                mime="audio/mp3"
            )

        except Exception as e:
            st.error(f"Kuch error aaya: {e}")
            st.info("Internet connection check karo, gTTS ko Google se connect hona padta hai.")
