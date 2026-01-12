import streamlit as st
import os

from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain_core.chat_history import InMemoryChatMessageHistory

from back import chat_response

answer = chat_response("What is prompt engineering?", session_id="user1")

# ----------------------------
# HuggingFace Token
# ----------------------------
os.environ["HUGGINGFACEHUB_API_TOKEN"] = "hf_YOUR_TOKEN_HERE"

# ----------------------------
# Prompt Template
# ----------------------------
template = ChatPromptTemplate.from_messages([
    ("system", "You are an AI assistant"),
    MessagesPlaceholder(variable_name="history"),
    ("human", "{input}")
])

# ----------------------------
# Session Memory Store
# ----------------------------
store = {}

def get_history(session_id: str):
    if session_id not in store:
        store[session_id] = InMemoryChatMessageHistory()
    return store[session_id]

# ----------------------------
# LLM
# ----------------------------
llm = ChatHuggingFace(
    llm=HuggingFaceEndpoint(
        repo_id="HuggingFaceH4/zephyr-7b-beta",
        task="text-generation"
    )
)

# ----------------------------
# Runnable with History
# ----------------------------
app_chain = RunnableWithMessageHistory(
    runnable=template | llm,
    get_session_history=get_history,
    input_messages_key="input",
    history_messages_key="history"
)

# ============================
# STREAMLIT UI
# ============================

st.set_page_config(page_title="AI Chatbot", page_icon="🤖")
st.title("🤖 AI Chatbot (LangChain + HuggingFace)")

session_id = st.session_state.get("session_id", "user1")

# Chat input
user_input = st.chat_input("Type your message...")

if user_input:
    with st.spinner("Thinking..."):
        response = app_chain.invoke(
            {"input": user_input},
            config={"configurable": {"session_id": session_id}}
        )

    # Display messages
    st.chat_message("user").write(user_input)
    st.chat_message("assistant").write(response.content)
