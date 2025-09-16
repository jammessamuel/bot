# Chat IA Google com Flask

Este projeto é um chat simples que utiliza Flask no backend e uma interface web moderna no frontend. Ele conecta-se à API Gemini do Google para responder perguntas em tempo real.

## Como rodar

1. **Clone o repositório e acesse a pasta:**
   ```bash
   git clone <url-do-repo>
   cd es
   ```

2. **Crie e ative o ambiente virtual:**
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```

3. **Instale as dependências:**
   ```bash
   pip install flask python-dotenv google-genai
   ```

4. **Configure sua chave da API:**
   - Crie um arquivo `.env` na raiz do projeto com:
     ```
     MY_API_KEY=seu_token_aqui
     ```

5. **Inicie o servidor Flask:**
   ```bash
   python app.py
   ```
   O app estará disponível em [http://localhost:5001](http://localhost:5001).

## Estrutura

- `app.py` — Backend Flask
- `main.py` — Cliente Gemini
- `templates/index.html` — Frontend
- `static/style.css` — Estilos

