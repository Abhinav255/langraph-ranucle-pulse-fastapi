from langchain.memory import ConversationBufferWindowMemory
from typing import Dict

class ConversationMemoryManager:
    def __init__(self):
        self._memories: Dict[str, ConversationBufferWindowMemory] = {}
    
    def get_memory(self, user_id: str) -> ConversationBufferWindowMemory:
        if user_id not in self._memories:
            self._memories[user_id] = ConversationBufferWindowMemory(
                k=5,  # Keep last 5 exchanges
                return_messages=True
            )
        return self._memories[user_id]
    
    def clear_memory(self, user_id: str):
        if user_id in self._memories:
            del self._memories[user_id]

memory_manager = ConversationMemoryManager()