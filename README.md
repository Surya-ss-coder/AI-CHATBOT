# 🤖 AI Chatbot

An intelligent AI chatbot built using Python, Streamlit, FastAPI, and FAISS.  
It can answer user queries, store memory, and provide contextual responses.

---

## 🚀 Features

- 💬 Chat with AI in real-time
- 🧠 Memory using JSON / FAISS
- ⚡ FastAPI backend support
- 🌐 Simple UI with Streamlit
- 🔐 Secure API key using .env

---

## 🛠️ Tech Stack

- Python
- Streamlit
- FastAPI
- FAISS
- OpenAI API
- dotenv

---

## 📂 Project Structure
project/
│── app.py
│── main.py (FastAPI)
│── chatbot/
│── data/
│── .env
│── requirements.txt
│── README.md


Create virtual environment:
python -m venv venv
venv\Scripts\activate  

Install dependencies:
pip install -r requirements.txt

Run Streamlit UI:
streamlit run app.py

Run FastAPI:
uvicorn main:app --reload