import os
import streamlit as st
from crewai import LLM


def get_llm():

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        try:
            api_key = st.secrets["GROQ_API_KEY"]
        except (KeyError, FileNotFoundError):
            pass

    if not api_key:
        raise ValueError("Groq API key is missing.")

    return LLM(
        model="groq/openai/gpt-oss-20b",
        api_key=api_key,
        temperature=0.2
    )
