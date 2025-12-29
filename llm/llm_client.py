import streamlit as st
from openai import OpenAI
from utils.config import AIPIPE_TOKEN, AIPIPE_OPENAI_BASE

@st.cache_resource
def get_client():
    return OpenAI(
        api_key=AIPIPE_TOKEN,
        base_url=AIPIPE_OPENAI_BASE
    )

def call_llm(prompt: str) -> str:
    client = get_client()

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a helpful document analysis assistant."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.2
    )

    return response.choices[0].message.content.strip()
