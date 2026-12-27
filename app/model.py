from langchain_ollama import ChatOllama
from app.prompts import test_case_prompt

# Initialize the model
model = ChatOllama(
    model="qwen2.5:3b",
    temperature=0
)
