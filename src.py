
import os
from dotenv import load_dotenv

load_dotenv()  # carrega .env

def get_api_key():
    api_key = os.getenv("MY_API_KEY")
    if not api_key:
        raise RuntimeError("MY_API_KEY não encontrada.")
    return api_key