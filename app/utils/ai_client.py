import os
from emergentintegrations.llm.chat import LlmChat, UserMessage

API_KEY = os.getenv("EMERGENT_LLM_KEY")

def get_chat_client(provider="openai", model="gpt-4o-mini", session_id="universal-session", system_message=None):
    system_message = system_message or "You are a helpful AI assistant."
    chat = LlmChat(api_key=API_KEY, session_id=session_id, system_message=system_message)
    return chat.with_model(provider, model)
