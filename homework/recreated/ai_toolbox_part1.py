import os
import requests
import streamlit as st
from prompt_lab import complete


def answer(messages, provider, temperature):
    if provider == "Hugging Face":
        return complete(messages, temperature=temperature)
    try:
        key = st.secrets.get("GROQ_API_KEY", os.getenv("GROQ_API_KEY", ""))
    except Exception:
        key = os.getenv("GROQ_API_KEY", "")
    if not key:
        raise RuntimeError("Set GROQ_API_KEY in the environment or Streamlit secrets.")
    response = requests.post(
        "https://api.groq.com/openai/v1/chat/completions",
        headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
        json={"model": "llama-3.3-70b-versatile", "messages": messages,
              "temperature": temperature, "max_completion_tokens": 500},
        timeout=60,
    )
    response.raise_for_status()
    return response.json()["choices"][0]["message"]["content"]


def main():
    st.set_page_config(page_title="Modular AI Toolbox", page_icon="🧰")
    st.title("Modular AI Toolbox — Part 1")
    st.write("Switch between an AI teaching assistant, summary helper, and simple explainer.")
    mode = st.sidebar.selectbox("Tool", ["AI Teaching Assistant", "Summarizer", "Explain Simply"])
    provider = st.sidebar.selectbox("AI provider", ["Groq", "Hugging Face"])
    temperature = st.sidebar.slider("Creativity", 0.0, 1.5, 0.4, 0.1)
    st.session_state.setdefault("toolbox_history", [])
    if mode == "AI Teaching Assistant":
        role = st.selectbox("Assistant role", ["Teacher", "Expert", "Friendly Helper"])
        question = st.chat_input("Ask a question")
        if question:
            prompt = f"Act as a {role}. Explain clearly for a school student and give one useful example.\nQuestion: {question}"
            try:
                response_text = answer([{"role": "user", "content": prompt}], provider, temperature)
                st.session_state.toolbox_history.append((question, response_text))
            except Exception as exc:
                st.error(str(exc))
        for question, answer in st.session_state.toolbox_history:
            with st.chat_message("user"):
                st.write(question)
            with st.chat_message("assistant"):
                st.write(answer)
        if st.button("Clear history"):
            st.session_state.toolbox_history = []
            st.rerun()
    else:
        text = st.text_area("Text")
        if st.button("Run tool") and text:
            instruction = "Summarize the text in five concise bullet points." if mode == "Summarizer" else "Explain the text in simple language for a 12-year-old, with one example."
            try:
                st.write(answer([{"role": "user", "content": instruction + "\n\n" + text}], provider, temperature))
            except Exception as exc:
                st.error(str(exc))


if __name__ == "__main__":
    main()
