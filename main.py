import os
from dotenv import load_dotenv
from google import genai

# Carrega o .env
load_dotenv()
api_key = os.getenv("MY_API_KEY")
if not api_key:
    raise RuntimeError("MY_API_KEY não encontrada.")

# Cria o cliente com a chave
client = genai.Client(api_key=api_key)