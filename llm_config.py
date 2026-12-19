
import os
import streamlit as st
from crewai import LLM


def get_llm():

    api_key = None

    # First check Streamlit Secrets
    try:
        api_key = st.secrets.get("GROQ_API_KEY")
    except Exception:
        pass

    # Check environment variable if necessary
    if not api_key:
        api_key = os.getenv("GROQ_API_KEY")

    if not api_key or not api_key.strip():
        raise ValueError(
            "Groq API key is missing. "
            "Check Streamlit Settings > Secrets."
        )

    return LLM(
        model="groq/openai/gpt-oss-20b",
        api_key=api_key.strip(),
        temperature=0.2
    )
