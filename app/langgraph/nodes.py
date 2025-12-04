from typing import Dict, Any
from langchain_core.messages import HumanMessage, AIMessage
from app.langchain.llm import get_llm
from app.langchain.tools_registry import get_tools_for_role
from app.core.logger import logger

class WorkflowNodes:
    @staticmethod
    def role_router(state: Dict[str, Any]) -> Dict[str, Any]:
        """Route to appropriate workflow based on user role"""
        role = state.get("role", "employee")
        
        if role == "employee":
            state["next_node"] = "employee_flow"
        elif role == "manager":
            state["next_node"] = "manager_flow"
        elif role == "hr":
            state["next_node"] = "hr_flow"
        elif role == "admin":
            state["next_node"] = "admin_flow"
        else:
            state["next_node"] = "employee_flow"  # Default
        
        logger.info(f"Routing user {state.get('user_id')} with role {role} to {state['next_node']}")
        return state
    
    @staticmethod
    def employee_flow(state: Dict[str, Any]) -> Dict[str, Any]:
        """Handle employee-specific workflow"""
        try:
            user_id = state["user_id"]
            role = state["role"]
            message = state["message"]
            
            # Get tools for employee
            tools = get_tools_for_role(role, user_id)
            
            # Check if user is asking for leave balance
            if "leave balance" in message.lower():
                # Use the get_leave_balance tool directly
                for tool in tools:
                    if tool.name == "get_leave_balance":
                        try:
                            result = tool.invoke({"user_id": user_id})
                            state["response"] = result
                            state["status"] = "completed"
                            return state
                        except Exception as tool_error:
                            logger.error(f"Tool error: {tool_error}")
                            break
            
            # Check if user is asking about attendance
            elif "attendance" in message.lower():
                for tool in tools:
                    if tool.name == "get_attendance_summary":
                        try:
                            result = tool.invoke({"user_id": user_id})
                            state["response"] = result
                            state["status"] = "completed"
                            return state
                        except Exception as tool_error:
                            logger.error(f"Tool error: {tool_error}")
                            break
            
            # For other queries, use LLM with context about available tools
            llm = get_llm()
            tool_descriptions = "\n".join([f"- {tool.name}: {tool.description}" for tool in tools])
            
            system_prompt = f"""You are an HRMS assistant for {role} users. 
            
Available tools:
{tool_descriptions}
            
Help with HR-related queries. If the user asks for specific data like leave balance or attendance, 
tell them you can help with that and suggest they use the specific commands."""
            
            messages = [
                HumanMessage(content=f"{system_prompt}\n\nUser query: {message}")
            ]
            
            response = llm.invoke(messages)
            state["response"] = response.content
            state["status"] = "completed"

        except Exception as e:
            logger.error(f"Error in employee_flow: {str(e)}")
            state["response"] = "I apologize, but I encountered an error processing your request. Please try again."
            state["status"] = "error"
        
        return state
    
    @staticmethod
    def manager_flow(state: Dict[str, Any]) -> Dict[str, Any]:
        """Handle manager-specific workflow (STUB)"""
        state["response"] = "Manager functionality is not yet implemented. Please contact your administrator."
        state["status"] = "completed"
        return state
    
    @staticmethod
    def hr_flow(state: Dict[str, Any]) -> Dict[str, Any]:
        """Handle HR-specific workflow (STUB)"""
        state["response"] = "HR functionality is not yet implemented. Please contact your administrator."
        state["status"] = "completed"
        return state
    
    @staticmethod
    def admin_flow(state: Dict[str, Any]) -> Dict[str, Any]:
        """Handle admin-specific workflow (STUB)"""
        state["response"] = "Admin functionality is not yet implemented. Please contact your administrator."
        state["status"] = "completed"
        return state
    
    @staticmethod
    def error_handler(state: Dict[str, Any]) -> Dict[str, Any]:
        """Handle errors in the workflow"""
        logger.error(f"Workflow error for user {state.get('user_id')}: {state.get('error', 'Unknown error')}")
        state["response"] = "I apologize, but I encountered an error. Please try again or contact support."
        state["status"] = "error"
        return state