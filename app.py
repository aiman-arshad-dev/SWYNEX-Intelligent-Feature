 
import os
import streamlit as st
from google import genai

# App configuration
st.set_page_config(
    page_title="Sentiment Analyzer",
    page_icon="😊"
)

st.title("Sentiment Analyzer")
st.write(
    "Text likho, AI batayega positive, negative ya neutral."
)

MAX_CHARS = 2000
MODEL_NAME = "gemini-2.5-flash"

# Get API key from Streamlit Secrets or environment
try:
    api_key = st.secrets.get("API_KEY") or os.getenv("API_KEY")
except Exception:
    api_key = os.getenv("API_KEY")


def analyze(text):

    if not api_key:
        return "Error: API key missing hai."

    if not text or not text.strip():
        return "Error: Text khali hai."

    if len(text) > MAX_CHARS:
        return f"Error: Text bohat lamba hai (max {MAX_CHARS} characters)."

    try:
        client = genai.Client(api_key=api_key)

        prompt = (
            "Classify the sentiment of the following text as "
            "exactly one of: Positive, Negative, or Neutral.\n"
            "Give one short reason.\n"
            "Format:\n"
            "Sentiment: <word>\n"
            "Reason: <reason>\n\n"
            f"Text: {text}"
        )

        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt
        )

        result = response.text

        if not result or not result.strip():
            return "Error: AI se empty response mila."

        return result.strip()

    except Exception as e:
        st.exception(e)
        return f"Error: {type(e).__name__}: {str(e)}"


# User input
user_text = st.text_area(
    "Apna text yahan likho",
    height=150,
    max_chars=MAX_CHARS
)

# Analyze button
if st.button("Analyze"):

    with st.spinner("Soch raha hun..."):
        result = analyze(user_text)

    if result.startswith("Error:"):
        st.error(result)
    else:
        st.success(result)
