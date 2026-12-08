import streamlit as st
import torch
from transformers import pipeline

st.markdown("""
<style>

.stApp {
    background-color: #E8F5EE;
    color: black;
}

h1, h2, h3, p, label {
    color: black !important;
}

.stTextArea textarea {
    background-color: white;
    color: black !important;
    border: 2px solid #81C9A8;
    border-radius: 10px;
}

.stButton button {
    background-color: #238B65;
    color: white;
    border-radius: 10px;
    width: 100%;
}
.stAlert p {
    color: white !important;
}

</style>
""", unsafe_allow_html=True)
st.title("📝Review Sentiment Analyzer")
st.subheader("Analyze Text and Generate Sentiment Predictions")
sent=pipeline("sentiment-analysis")
user_input=st.text_area(
    "✍️ Enter Your Text or Sentence:",
    height=180,
    placeholder="Write your text here..."
)
if st.button("predict sentiment"):
    if user_input:
        with st.spinner("analysing tetx..."):
            result=sent(user_input)[0]
        label = result["label"]
        st.subheader("📊 Prediction Result")
        if label == "POSITIVE":
            st.success("😊 Positive Sentiment")
        else:
            st.error("😞 Negative Sentiment")

    else:
        str.error("please enter text..")