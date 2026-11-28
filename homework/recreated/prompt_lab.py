import os
import requests
import streamlit as st

API_URL = "https://router.huggingface.co/v1/chat/completions"
MODELS = {
    "Teaching assistant": "HuggingFaceH4/zephyr-7b-beta",
    "Math tutor": "HuggingFaceH4/zephyr-7b-beta",
    "Writing coach": "HuggingFaceH4/zephyr-7b-beta",
}
ROLES = {
    "Friendly teacher": "Explain clearly for a school student, use one example, and ask a quick check question.",
    "Step-by-step expert": "Give a careful numbered explanation and state assumptions.",
    "Friendly helper": "Be encouraging, concise, and practical.",
}


def token_value():
    try:
        return st.secrets.get("HF_TOKEN", os.getenv("HF_TOKEN", ""))
    except Exception:
        return os.getenv("HF_TOKEN", "")


def complete(messages, temperature=0.4, max_tokens=500):
    token = token_value()
    if not token:
        raise RuntimeError("Set HF_TOKEN in the environment or Streamlit secrets.")
    response = requests.post(
        API_URL,
        headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"},
        json={"model": MODELS["Teaching assistant"], "messages": messages,
              "temperature": temperature, "max_tokens": max_tokens},
        timeout=60,
    )
    response.raise_for_status()
    return response.json()["choices"][0]["message"]["content"]


def refine_prompt(text, audience, format_name, context):
    return (f"Task: {text.strip()}\nAudience: {audience}\nContext: {context.strip()}\n"
            f"Required format: {format_name}\nInclude constraints and success criteria."
            if text.strip() else "")


def main():
    st.set_page_config(page_title="Prompt Lab", page_icon="🧠", layout="wide")
    st.title("Prompt Lab: AI Learning and Writing Tools")
    tool = st.sidebar.selectbox("Choose a project", [
        "Teaching assistant with memory", "Role-based teaching assistant", "Math tutor",
        "Essay writing coach", "Bias and token-limit lab", "Feedback improvement loop",
        "Zero-shot, one-shot and few-shot", "Temperature prompt lab", "Prompt refinement",
        "Safe image prompt filter",
    ])
    st.session_state.setdefault("history", [])
    if tool == "Prompt refinement":
        task = st.text_area("Your starting prompt")
        audience = st.text_input("Audience", "middle-school students")
        context = st.text_area("Useful context")
        fmt = st.selectbox("Output format", ["Short explanation", "Numbered steps", "Table", "Quiz"])
        refined = refine_prompt(task, audience, fmt, context)
        st.text_area("Refined prompt", refined, height=160)
        if st.button("Compare outputs") and refined:
            try:
                a, b = complete([{"role": "user", "content": task}]), complete([{"role": "user", "content": refined}])
                st.subheader("Original")
                st.write(a)
                st.subheader("Refined")
                st.write(b)
            except Exception as exc:
                st.error(str(exc))
        return
    if tool == "Temperature prompt lab":
        prompt = st.text_area("Give the model a task")
        temp = st.slider("Temperature", 0.0, 1.5, 0.4, 0.1)
        if st.button("Generate") and prompt:
            try:
                st.write(complete([{"role": "user", "content": prompt}], temp))
            except Exception as exc:
                st.error(str(exc))
        return
    if tool == "Zero-shot, one-shot and few-shot":
        text = st.text_area("Text to classify or transform")
        examples = st.text_area("One example per line: input => output")
        task = st.text_input("Task", "Classify each review as positive or negative")
        mode = st.radio("Context size", ["Zero-shot", "One-shot", "Few-shot"], horizontal=True)
        if st.button("Run comparison") and text:
            chosen = examples.splitlines()[:(0 if mode == "Zero-shot" else 1 if mode == "One-shot" else 5)]
            prompt = task + "\nExamples:\n" + "\n".join(chosen) + "\nInput: " + text
            try:
                st.write(complete([{"role": "user", "content": prompt}]))
            except Exception as exc:
                st.error(str(exc))
        return
    if tool == "Bias and token-limit lab":
        prompt = st.text_area("Question or text to improve")
        max_tokens = st.slider("Maximum output tokens", 40, 900, 300, 20)
        if st.button("Compare neutral framing") and prompt:
            safer = ("Consider multiple reasonable perspectives. Avoid stereotypes and unsupported assumptions. "
                     "State uncertainty. Answer the following: " + prompt)
            try:
                col1, col2 = st.columns(2)
                col1.write(complete([{"role": "user", "content": prompt}], max_tokens=max_tokens))
                col2.write(complete([{"role": "user", "content": safer}], max_tokens=max_tokens))
            except Exception as exc:
                st.error(str(exc))
        st.caption("Changing wording is a prompt technique, not a guarantee that a model is unbiased.")
        return
    if tool == "Feedback improvement loop":
        task = st.text_area("Task")
        feedback = st.text_area("Feedback to apply to the next version")
        if st.button("Create and revise") and task:
            try:
                draft = complete([{"role": "user", "content": task}])
                st.subheader("Draft")
                st.write(draft)
                revised = complete([{"role": "user", "content": f"Task: {task}\nDraft: {draft}\nFeedback: {feedback}\nRevise the draft."}])
                st.subheader("Revised")
                st.write(revised)
            except Exception as exc:
                st.error(str(exc))
        return
    if tool == "Safe image prompt filter":
        prompt = st.text_area("Describe an image")
        blocked = ("sexual", "nude", "weapon", "self-harm", "hurt someone", "minor in danger")
        if st.button("Check prompt"):
            normalized = " ".join(prompt.lower().split())
            if not normalized:
                st.warning("Enter a description first.")
            elif any(word in normalized for word in blocked):
                st.error("This classroom filter blocks that prompt. Try a safe subject or scene.")
            else:
                st.success("The simple word filter found no blocked phrase. Review prompts before sending them to an image service.")
        return
    if tool == "Essay writing coach":
        essay = st.text_area("Essay draft", height=220)
        style = st.selectbox("Style", ["Formal", "Conversational"])
        audience = st.text_input("Target audience", "classmates")
        feedback = st.text_area("Your feedback on the previous version")
        if st.button("Review and refine") and essay:
            prompt = f"Improve clarity and flow while preserving the student's ideas. Style: {style}. Audience: {audience}. Feedback: {feedback}. Return revised essay, then a short change log.\n\n{essay}"
            try:
                st.write(complete([{"role": "user", "content": prompt}]))
            except Exception as exc:
                st.error(str(exc))
        return
    role = st.selectbox("Assistant role", list(ROLES)) if tool == "Role-based teaching assistant" else "Friendly teacher"
    if tool == "Math tutor":
        role_prompt = "Teach the method step by step, check the arithmetic, and invite the learner to try the next step. Do not only give an unexplained answer."
    elif tool in ("Teaching assistant with memory", "Role-based teaching assistant"):
        role_prompt = ROLES[role]
    else:
        role_prompt = "Solve the math question step by step and verify the result."
    for item in st.session_state.history[-12:]:
        with st.chat_message(item["role"]):
            st.write(item["content"])
    question = st.chat_input("Ask a question")
    if question:
        st.session_state.history.append({"role": "user", "content": question})
        try:
            messages = [{"role": "system", "content": role_prompt}] + st.session_state.history[-10:]
            answer = complete(messages)
            st.session_state.history.append({"role": "assistant", "content": answer})
            st.rerun()
        except Exception as exc:
            st.error(str(exc))
    if st.button("Clear conversation"):
        st.session_state.history = []
        st.rerun()


if __name__ == "__main__":
    main()
