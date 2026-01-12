import os

from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain_core.chat_history import InMemoryChatMessageHistory

# --------------------------------------------------
# HuggingFace API Token
# --------------------------------------------------
# Recommended: set this in .env or system environment
# os.environ["HUGGINGFACEHUB_API_TOKEN"] = "hf_YOUR_TOKEN"

# --------------------------------------------------
# Prompt Template
# --------------------------------------------------
template = ChatPromptTemplate.from_messages([
    ("system", "You are an AI assistant"),
    MessagesPlaceholder(variable_name="history"),
    ("human", "{input}")
])

# --------------------------------------------------
# In-memory session store
# --------------------------------------------------
store = {}

def get_history(session_id: str):
    if session_id not in store:
        store[session_id] = InMemoryChatMessageHistory()
    return store[session_id]

# --------------------------------------------------
# HuggingFace LLM
# --------------------------------------------------
endpoint = HuggingFaceEndpoint(
    repo_id="HuggingFaceH4/zephyr-7b-beta",
    task="text-generation"
)

llm = ChatHuggingFace(llm=endpoint)

# --------------------------------------------------
# Runnable with Message History
# --------------------------------------------------
chat_backend = RunnableWithMessageHistory(
    runnable=template | llm,
    get_session_history=get_history,
    input_messages_key="input",
    history_messages_key="history"
)

# --------------------------------------------------
# Helper function for frontend
# --------------------------------------------------
def chat_response(user_input: str, session_id: str = "user1"):
    response = chat_backend.invoke(
        {"input": user_input},
        config={"configurable": {"session_id": session_id}}
    )
    return response.content
