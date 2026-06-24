from langchain_huggingface import HuggingFaceEmbeddings
from config import settings

embeddings = HuggingFaceEmbeddings(
    model_name=settings.EMBEDDING_MODEL
)

text = "LangChain makes building AI applications easier."

vector = embeddings.embed_query(text)

print(f"Vector Dimension: {len(vector)}")
print(vector[:10])