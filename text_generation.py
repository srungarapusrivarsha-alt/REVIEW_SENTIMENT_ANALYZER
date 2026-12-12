import torch
import streamlit as st
from transformers import pipeline

st.markdown("""
<style>
.stApp {
    background-image: url("https://img.magnific.com/free-photo/ai-technology-brain-background-digital-transformation-concept_53876-124674.jpg?semt=ais_hybrid&w=740&q=80");
    background-size: cover;
    background-position: center;
    background-attachment: fixed;
}

h1, h2, h3 {
    color: black !important;
}

p, label {
    color: black !important;
}

.stTextArea textarea {
    background-color: white !important;
    color: black !important;
}

.stButton button {
    background-color:#87CEEB;
    color: white;
    border-radius: 8px;
}

</style>
""", unsafe_allow_html=True)

st.title("AI Content Generator🤖")
st.write("🧠 Explore the power of AI-powered text generation")

generator = pipeline(
    "text-generation",
    model="Qwen/Qwen2.5-0.5B-Instruct"
)


prompt = st.text_area("✍️ Enter your prompt (e.g., Write a story about friendship)")


if st.button("Generate"):

    if prompt:

        result = generator(
            prompt,
            max_new_tokens=200,
            num_return_sequences=1,
            do_sample=False
        )

        st.subheader("Generated Content")
        st.write(result[0]["generated_text"])

    else:
        st.warning("Please enter a prompt")
