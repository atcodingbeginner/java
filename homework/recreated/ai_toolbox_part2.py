import os
import requests
import streamlit as st

API_URL = "https://router.huggingface.co/v1/chat/completions"
BLOCKED_PHRASES = ("make a weapon", "hurt someone", "self-harm", "sexual content involving minors")


def get_token():
    try:
        return st.secrets.get("HF_TOKEN", os.getenv("HF_TOKEN", ""))
    except Exception:
        return os.getenv("HF_TOKEN", "")


def check_prompt(text):
    cleaned = " ".join(text.split())
    lowered = cleaned.casefold()
    for phrase in BLOCKED_PHRASES:
        if phrase in lowered:
            return False, "This prompt needs to be changed before the app can continue."
    return bool(cleaned), "Enter a prompt first." if not cleaned else ""


def ask_model(messages, model, token):
    response = requests.post(
        API_URL,
        headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"},
        json={"model": model, "messages": messages, "max_tokens": 500, "temperature": 0.6},
        timeout=60,
    )
    response.raise_for_status()
    data = response.json()
    return data["choices"][0]["message"]["content"].strip()


def run_tool(tool, text, model, token):
    if tool == "Safe image prompt":
        allowed, reason = check_prompt(text)
        if not allowed:
            raise ValueError(reason)
        messages = [
            {"role": "system", "content": "Rewrite the user's idea as a safe, age-appropriate image-generation prompt. Do not include real people's private information or harmful instructions."},
            {"role": "user", "content": text},
        ]
    elif tool == "Summarize":
        messages = [
            {"role": "system", "content": "Summarize the user's text in a few clear bullet points for a student."},
            {"role": "user", "content": text},
        ]
    elif tool == "Explain simply":
        messages = [
            {"role": "system", "content": "Explain the user's topic in simple language with one example."},
            {"role": "user", "content": text},
        ]
    else:
        messages = [
            {"role": "system", "content": "Give a helpful, clear response suitable for a middle-school student."},
            {"role": "user", "content": text},
        ]
    return ask_model(messages, model, token)


st.set_page_config(page_title="AI Toolbox", page_icon="🧰", layout="centered")
st.title("AI Toolbox Upgrade")
st.caption("Choose a tool, enter text, and get a helpful response.")

if "history" not in st.session_state:
    st.session_state.history = []

with st.sidebar:
    st.header("Settings")
    model = st.text_input("Hugging Face model", value="Qwen/Qwen2.5-7B-Instruct")
    tool = st.selectbox("Choose a tool", ["Ask AI", "Summarize", "Explain simply", "Safe image prompt"])
    st.caption("Add HF_TOKEN to Streamlit secrets or your environment to enable AI responses.")
    if st.button("Clear conversation"):
        st.session_state.history = []
        st.rerun()

for item in st.session_state.history:
    with st.chat_message(item["role"]):
        st.markdown(item["content"])

text = st.chat_input("Type your question or prompt")
if text:
    if tool == "Safe image prompt":
        allowed, reason = check_prompt(text)
        if not allowed:
            st.warning(reason)
        else:
            st.session_state.history.append({"role": "user", "content": text})
            token = get_token()
            if not token:
                st.error("AI is not configured yet. Set HF_TOKEN, then try again.")
            else:
                with st.spinner("Working..."):
                    try:
                        answer = run_tool(tool, text, model, token)
                        st.session_state.history.append({"role": "assistant", "content": answer})
                        st.rerun()
                    except requests.RequestException as error:
                        st.error(f"The AI service could not complete the request: {error}")
                    except (ValueError, KeyError, IndexError) as error:
                        st.error(f"The response could not be processed: {error}")
    else:
        st.session_state.history.append({"role": "user", "content": text})
        token = get_token()
        if not token:
            st.error("AI is not configured yet. Set HF_TOKEN, then try again.")
        else:
            with st.spinner("Working..."):
                try:
                    answer = run_tool(tool, text, model, token)
                    st.session_state.history.append({"role": "assistant", "content": answer})
                    st.rerun()
                except requests.RequestException as error:
                    st.error(f"The AI service could not complete the request: {error}")
                except (ValueError, KeyError, IndexError) as error:
                    st.error(f"The response could not be processed: {error}")

if st.session_state.history:
    transcript = "\n\n".join(f"{item['role'].title()}: {item['content']}" for item in st.session_state.history)
    st.download_button("Download conversation", transcript, file_name="ai_toolbox_conversation.txt")
