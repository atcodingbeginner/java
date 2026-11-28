import io
import os
import streamlit as st
from huggingface_hub import InferenceClient


BLOCKED = ("sexual", "nude", "weapon", "self-harm", "hurt someone", "minor in danger")


def main():
    st.set_page_config(page_title="Safe Image Prompt Studio", page_icon="🎨")
    st.title("Safe AI Image Prompt Studio")
    prompt = st.text_area("Describe a safe image to create", placeholder="A friendly robot reading in a sunny library")
    model = st.selectbox("Image model", ["black-forest-labs/FLUX.1-schnell", "Qwen/Qwen-Image"])
    steps = st.slider("Inference steps", 1, 8, 4)
    normalized = " ".join(prompt.lower().split())
    safe = bool(normalized) and not any(term in normalized for term in BLOCKED)
    if prompt and not safe:
        st.error("The prompt is empty or contains a phrase blocked by this basic classroom filter. Please rewrite it safely.")
    if st.button("Generate image", disabled=not safe):
        token = os.getenv("HF_TOKEN", "")
        if not token:
            try:
                token = st.secrets.get("HF_TOKEN", "")
            except Exception:
                token = ""
        if not token:
            st.error("Add an HF_TOKEN with Inference Providers access to Streamlit secrets or the environment.")
            return
        try:
            client = InferenceClient(api_key=token)
            image = client.text_to_image(prompt=prompt, model=model, num_inference_steps=steps)
            st.image(image, caption="Generated image")
            buffer = io.BytesIO()
            image.save(buffer, format="PNG")
            st.download_button("Download PNG", buffer.getvalue(), "generated_image.png", "image/png")
        except Exception as exc:
            st.error(f"The image provider could not complete the request: {exc}")
    st.caption("The phrase filter is a small demonstration, not a complete safety system. Review prompts and generated images.")


if __name__ == "__main__":
    main()
