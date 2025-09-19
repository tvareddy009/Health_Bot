# 🩺 HealthBot — AI-Powered Women’s Health Assistant

HealthBot is a **Flask** web app that uses **LangChain + OpenAI + spaCy** to answer women’s health questions via a clean chat UI.

## Features
- Conversational AI (LangChain + OpenAI)
- spaCy preprocessing (`en_core_web_sm`)
- Chat history endpoint
- .env-based config (`python-dotenv`)
- Docker/Gunicorn production setup

## Requirements
- Python **3.11**
- OpenAI API key
- (Optional) Docker

## Local Setup
```bash
/opt/homebrew/bin/python3.11 -m venv .venv
source .venv/bin/activate
pip install -U pip setuptools wheel
pip install -r requirements.txt
python -m spacy download en_core_web_sm
cp .env.example .env
# edit .env with your key
export FLASK_APP=app.py
python -m flask run --port 8000
