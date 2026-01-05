from dotenv import load_dotenv
from openai import openai

load_dotenv()

client = OpenAI()

text = "Eiffel Tower is in Paris and is a famous landmark,It is 324 meters tall"
response = client.embeddings.creat(
    input = text,
    model = "text-embedding-3-small"
)
print("Vector Embeddings",response.data[0].embedding)
