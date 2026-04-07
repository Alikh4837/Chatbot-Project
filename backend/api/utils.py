from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.runnables import RunnableWithMessageHistory
from langchain_community.chat_message_histories import ChatMessageHistory
from .models import Message, ChatSession

llm = ChatOllama(model="llama3", temperature=0.7)

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful and friendly AI assistant."),
    MessagesPlaceholder(variable_name="history"),
    ("human", "{question}")
])

chain = prompt | llm

# Simple in-memory store (we will load from DB when needed)
store = {}

def get_session_history(session_id: str):
    if session_id not in store:
        store[session_id] = ChatMessageHistory()
    return store[session_id]

conversational_chain = RunnableWithMessageHistory(
    chain,
    get_session_history,
    input_messages_key="question",
    history_messages_key="history",
)

def get_or_create_session(session_id: int):
    session, _ = ChatSession.objects.get_or_create(id=session_id)
    return session

def save_message(session_id: int, role: str, content: str):
    session = get_or_create_session(session_id)
    Message.objects.create(session=session, role=role, content=content)