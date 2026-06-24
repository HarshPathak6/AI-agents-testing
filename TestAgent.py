from langchain_openai import ChatOpenAI
from config import settings

print("Step 1")

llm = ChatOpenAI(
    model=settings.OPENROUTER_POOLSIDE_MODEL,
    api_key=settings.OPENROUTER_API_KEY,
    base_url="https://openrouter.ai/api/v1",
    temperature=settings.TEMPERATURE,
    max_completion_tokens=settings.MAX_COMPLETION_TOKENS
)

print("Step 2")

response = llm.invoke("Say Hello and Goodbye back to me in a funny way.")

print("Step 3")

print(response.content)