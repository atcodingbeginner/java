import io
import random
import wave
from datetime import datetime
import numpy as np
import streamlit as st

LANGUAGES = {"Spanish": "es", "French": "fr", "Hindi": "hi", "German": "de", "Japanese": "ja", "English": "en", "Italian": "it"}
SPEECH_LANGUAGES = {"Spanish": "es-ES", "French": "fr-FR", "Hindi": "hi-IN", "German": "de-DE", "Japanese": "ja-JP", "English": "en-US", "Italian": "it-IT"}
JOKES = ["Why did the computer get cold? It left its Windows open.", "Why do programmers prefer dark mode? Because light attracts bugs."]


def transcribe(audio_bytes, language="en-US"):
    import speech_recognition as sr
    recognizer = sr.Recognizer()
    with sr.AudioFile(io.BytesIO(audio_bytes)) as source:
        audio = recognizer.record(source)
    return recognizer.recognize_google(audio, language=language)


def main():
    st.set_page_config(page_title="Voice Project Workshop", page_icon="🎙️")
    st.title("Voice Project Workshop")
    project = st.sidebar.selectbox("Choose a project", [
        "My Voice, My Words: Speech to Text", "Say & See: Speech Studio",
        "Voice Master: Text to Speech", "Smart Command Pro", "Real-Time Speech Translation",
    ])
    st.session_state.setdefault("voice_history", [])
    if project in ("My Voice, My Words: Speech to Text", "Say & See: Speech Studio", "Real-Time Speech Translation"):
        if project == "Real-Time Speech Translation":
            source = st.selectbox("Source language", list(LANGUAGES), index=list(LANGUAGES).index("English"))
            target = st.selectbox("Target language", list(LANGUAGES), index=list(LANGUAGES).index("Spanish"))
        audio = st.audio_input("Record a short voice clip")
        if audio and st.button("Transcribe"):
            try:
                transcript = transcribe(audio.getvalue(), SPEECH_LANGUAGES[source] if project == "Real-Time Speech Translation" else "en-US")
                st.session_state.voice_history.append(transcript)
                st.write("Transcript:", transcript)
                if project == "Real-Time Speech Translation":
                    from deep_translator import GoogleTranslator
                    translated = GoogleTranslator(source=LANGUAGES[source], target=LANGUAGES[target]).translate(transcript)
                    st.write(f"Translation ({target}):", translated)
                if project == "Say & See: Speech Studio":
                    st.audio(audio)
                    try:
                        with wave.open(io.BytesIO(audio.getvalue()), "rb") as recording:
                            frame_count = min(recording.getnframes(), recording.getframerate() * 20)
                            samples = np.frombuffer(recording.readframes(frame_count), dtype=np.int16)
                            if recording.getnchannels() > 1:
                                samples = samples.reshape(-1, recording.getnchannels()).mean(axis=1)
                            st.line_chart(samples[::max(1, len(samples) // 1500)])
                            st.caption(f"Sample rate: {recording.getframerate()} Hz; plotted amplitude samples from the recording.")
                    except (wave.Error, EOFError):
                        st.info("The recording format could not be decoded as WAV for waveform plotting.")
            except Exception as exc:
                st.error(f"Speech recognition could not complete: {exc}")
        if st.session_state.voice_history:
            st.subheader("Session transcripts")
            for line in st.session_state.voice_history:
                st.write("•", line)
        return
    if project == "Voice Master: Text to Speech":
        text = st.text_area("Text for the assistant to speak")
        language = st.selectbox("Voice language", list(LANGUAGES))
        if st.button("Speak") and text:
            try:
                from gtts import gTTS
                stream = io.BytesIO()
                gTTS(text=text, lang=LANGUAGES[language]).write_to_fp(stream)
                st.audio(stream.getvalue(), format="audio/mp3")
                st.download_button("Download speech", stream.getvalue(), "speech.mp3", "audio/mpeg")
            except Exception as exc:
                st.error(f"Text to speech needs gTTS and an internet connection: {exc}")
        return
    command = st.text_input("Type a voice-assistant command", placeholder="What time is it?")
    if command:
        lowered = command.lower()
        if "time" in lowered:
            answer = datetime.now().astimezone().strftime("It is %I:%M %p on %A, %B %d.")
        elif "joke" in lowered:
            answer = random.choice(JOKES)
        elif "date" in lowered or "day" in lowered:
            answer = datetime.now().astimezone().strftime("Today is %A, %B %d, %Y.")
        elif "hello" in lowered or "hi" == lowered:
            answer = "Hello! I can tell the time, date, or a joke."
        else:
            answer = "I don't know that command yet. Try asking for the time, date, or a joke."
        st.session_state.voice_history.append(f"You: {command}\nAssistant: {answer}")
        st.write(answer)
    for item in st.session_state.voice_history:
        with st.expander(item.splitlines()[0]):
            st.write(item)


if __name__ == "__main__":
    main()
