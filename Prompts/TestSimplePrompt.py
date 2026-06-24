from langchain_openai import ChatOpenAI
from config import settings
import streamlit as st

model = ChatOpenAI(
    model=settings.OPENROUTER_GEMMA_MODEL,
    api_key=settings.OPENROUTER_API_KEY,
    base_url="https://openrouter.ai/api/v1"
)

st.header('Research Tool')

user_input = st.text_input('Enter your prompt')

if st.button('Summarize'):
    result = model.invoke(user_input)
    st.write(result.content)

    