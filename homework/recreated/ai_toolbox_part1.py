import streamlit as st
from prompt_lab import complete


def main():
    st.set_page_config(page_title="Modular AI Toolbox", page_icon="🧰")
    st.title("Modular AI Toolbox — Part 1")
    st.write("Switch between an AI teaching assistant, summary helper, and simple explainer.")
    mode = st.sidebar.selectbox("Tool", ["AI Teaching Assistant", "Summarizer", "Explain Simply"])
    st.session_state.setdefault("toolbox_history", [])
    if mode == "AI Teaching Assistant":
        role = st.selectbox("Assistant role", ["Teacher", "Expert", "Friendly Helper"])
        question = st.chat_input("Ask a question")
        if question:
            prompt = f"Act as a {role}. Explain clearly for a school student and give one useful example.\nQuestion: {question}"
            try:
                answer = complete([{"role": "user", "content": prompt}])
                st.session_state.toolbox_history.append((question, answer))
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
                st.write(complete([{"role": "user", "content": instruction + "\n\n" + text}]))
            except Exception as exc:
                st.error(str(exc))


if __name__ == "__main__":
    main()
