import io
import streamlit as st

LANGUAGES = {"Spanish": "es", "French": "fr", "Hindi": "hi", "German": "de", "Japanese": "ja", "Italian": "it", "English": "en"}


def main():
    st.set_page_config(page_title="Voice Translator", page_icon="🌐")
    st.title("Voice Translator")
    st.write("Record English speech, transcribe it, translate it, and optionally play the translated text.")
    target = st.selectbox("Translate to", list(LANGUAGES))
    audio = st.audio_input("Record English speech")
    if audio and st.button("Translate recording"):
        try:
            import speech_recognition as sr
            recognizer = sr.Recognizer()
            with sr.AudioFile(io.BytesIO(audio.getvalue())) as source:
                recording = recognizer.record(source)
            transcript = recognizer.recognize_google(recording, language="en-US")
            from deep_translator import GoogleTranslator
            translated = GoogleTranslator(source="en", target=LANGUAGES[target]).translate(transcript)
            st.write("Recognized English:", transcript)
            st.write(f"Translated ({target}):", translated)
            from gtts import gTTS
            speech = io.BytesIO()
            gTTS(translated, lang=LANGUAGES[target]).write_to_fp(speech)
            st.audio(speech.getvalue(), format="audio/mp3")
            st.download_button("Download translation audio", speech.getvalue(), "translation.mp3", "audio/mpeg")
        except Exception as exc:
            st.error(f"Translation needs the speech and translation packages plus an internet connection: {exc}")
    st.caption("This records a short clip through the browser; it is not continuous streaming translation.")


if __name__ == "__main__":
    main()
