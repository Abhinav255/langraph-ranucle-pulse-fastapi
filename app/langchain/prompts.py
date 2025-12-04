from langchain.prompts import ChatPromptTemplate

BASE_SYSTEM_PROMPT = """You are an HRMS (Human Resource Management System) assistant. 
You help employees with HR-related tasks like leave applications, attendance queries, and general HR information.
Always be professional, helpful, and concise in your responses."""

ROLE_PROMPTS = {
    "employee": """You are assisting an employee. You can help with:
- Applying for leave
- Checking leave balance
- Viewing attendance summary
- General HR queries
Always validate requests and provide clear, actionable responses.""",
    
    "manager": """You are assisting a manager. (STUB - Not implemented yet)""",
    "hr": """You are assisting an HR representative. (STUB - Not implemented yet)""",
    "admin": """You are assisting an admin. (STUB - Not implemented yet)"""
}

def get_role_prompt(role: str) -> str:
    return ROLE_PROMPTS.get(role, ROLE_PROMPTS["employee"])

def create_chat_prompt(role: str) -> ChatPromptTemplate:
    system_prompt = f"{BASE_SYSTEM_PROMPT}\n\n{get_role_prompt(role)}"
    
    return ChatPromptTemplate.from_messages([
        ("system", system_prompt),
        ("human", "{input}"),
        ("placeholder", "{agent_scratchpad}")
    ])