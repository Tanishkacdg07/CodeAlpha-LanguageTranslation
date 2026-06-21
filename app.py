import streamlit as st
from deep_translator import GoogleTranslator
from gtts import gTTS
import os
import base64

st.set_page_config(
    page_title="Language Translation Tool",
    page_icon="🌍",
    layout="centered"
)

st.title("🌍 AI Language Translation Tool")
st.write("Translate text into different languages instantly!")

languages = {
    "English": "en",
    "Hindi": "hi",
    "French": "fr",
    "Spanish": "es",
    "German": "de",
    "Japanese": "ja",
    "Chinese": "zh-CN",
    "Arabic": "ar"
}

text = st.text_area("Enter text to translate")

target_language = st.selectbox(
    "Select Target Language",
    list(languages.keys())
)



if st.button("Translate"):
    if text.strip() == "":
        st.warning("Please enter some text.")
    else:
        translated = GoogleTranslator(
            source='auto',
            target=languages[target_language]
        ).translate(text)

        st.success("Translation Completed!")

        st.subheader("Translated Text")
        st.write(translated)

        tts = gTTS(
            text=translated,
            lang=languages[target_language],
            slow=False
        )

        audio_file = "translated_audio.mp3"
        tts.save(audio_file)

        audio = open(audio_file, "rb")
        st.audio(audio.read(), format="audio/mp3")

        with open(audio_file, "rb") as file:
            st.download_button(
                label="Download Audio",
                data=file,
                file_name="translated_audio.mp3",
                mime="audio/mp3"
            )