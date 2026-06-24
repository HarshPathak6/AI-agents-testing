from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from config import settings

llm = HuggingFaceEndpoint(
    repo_id=settings.HUGGINGFACE_FASTCONTEXT_MODEL,
    huggingfacehub_api_token=settings.HUGGINGFACEHUB_ACCESS_TOKEN,
    temperature=settings.TEMPERATURE,
    max_new_tokens=settings.MAX_COMPLETION_TOKENS
)

chat = ChatHuggingFace(llm=llm)

response = chat.invoke("What is the capital of USA?")

print(response.content)