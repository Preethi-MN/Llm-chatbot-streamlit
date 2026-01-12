# 🤖 AI Chatbot using LangChain & Hugging Face

This project is an AI-powered chatbot built using **LangChain**, **Hugging Face Large Language Models**, and **Streamlit**.  
It provides an interactive chat interface with conversation memory, allowing users to have continuous and context-aware conversations.

---

## 📌 About the Project

The chatbot uses a Hugging Face-hosted language model to generate responses based on user input.  
LangChain is used to manage prompt templates, message history, and model interaction, while Streamlit provides a clean and simple user interface.

The project is divided into two parts:
- **Backend (`back.py`)** – Handles the language model, prompt logic, and chat memory
- **Frontend (`app.py`)** – Manages the user interface and user interaction

---

## ⚙️ How It Works

1. The user enters a message in the Streamlit chat interface.
2. The frontend (`app.py`) sends the user input to the backend function.
3. The backend (`back.py`) processes the input using:
   - A predefined prompt template
   - Session-based message history
   - A Hugging Face language model
4. The model generates a response while considering previous messages.
5. The response is sent back to the frontend and displayed in the chat window.
6. Chat history is maintained per session to enable contextual conversations.

---

## 🧠 Key Concepts Used

- Prompt Templates for structured conversations
- Session-based memory using in-memory message history
- Hugging Face LLM integration via LangChain
- Separation of frontend and backend logic

---

## 🎯 Purpose of the Project

This project demonstrates how to:
- Build an AI chatbot using modern LLM frameworks
- Integrate Hugging Face models with LangChain
- Maintain conversational context
- Create a simple AI application using Streamlit

---

