import os
import streamlit as st
import google.generativeai as genai

st.set_page_config(page_title="Sentiment Analyzer", page_icon="😊")
st.title("Sentiment Analyzer")
st.write("Text likho, AI batayega positive, negative ya neutral.")

api_key = st.secrets.get("API_KEY", os.getenv("API_KEY"))

MAX_CHARS = 2000


def analyze(text):
    if not api_key:
        return "Error: API key missing hai."
    if not text or not text.strip():
        return "Error: Text khali hai."
    if len(text) > MAX_CHARS:
        return f"Error: Text bohat lamba hai (max {MAX_CHARS} characters)."
    try:
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel("gemini-2.0-flash")
        prompt = (
            "Classify the sentiment of the text as exactly one word: "
            "Positive, Negative, or Neutral. Then give one short reason.\n"
            "Format: Sentiment: <word>\nReason: <reason>\n\n"
            f"Text: {text}"
        )
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Error: API call fail hui ({type(e).__name__}). Dobara try karo."


user_text = st.text_area("Apna text yahan likho", height=150)

if st.button("Analyze"):
    with st.spinner("Soch raha hun..."):
        result = analyze(user_text)
    if result.startswith("Error"):
        st.error(result)
    else:
        st.success(result)
