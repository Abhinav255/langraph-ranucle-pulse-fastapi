from typing import Dict, Any, TypedDict
from langgraph.graph import StateGraph, END
from app.langgraph.nodes import WorkflowNodes

class WorkflowState(TypedDict):
    user_id: str
    role: str
    message: str
    response: str
    status: str
    next_node: str

def create_hrms_workflow():
    """Create the main HRMS workflow using LangGraph"""
    
    # Define the workflow state
    workflow = StateGraph(WorkflowState)
    
    # Add nodes
    workflow.add_node("role_router", WorkflowNodes.role_router)
    workflow.add_node("employee_flow", WorkflowNodes.employee_flow)
    workflow.add_node("manager_flow", WorkflowNodes.manager_flow)
    workflow.add_node("hr_flow", WorkflowNodes.hr_flow)
    workflow.add_node("admin_flow", WorkflowNodes.admin_flow)
    
    # Set entry point
    workflow.set_entry_point("role_router")
    
    # Add conditional edges from role_router
    workflow.add_conditional_edges(
        "role_router",
        lambda state: state.get("next_node", "employee_flow"),
        {
            "employee_flow": "employee_flow",
            "manager_flow": "manager_flow",
            "hr_flow": "hr_flow",
            "admin_flow": "admin_flow"
        }
    )
    
    # Add edges to END
    workflow.add_edge("employee_flow", END)
    workflow.add_edge("manager_flow", END)
    workflow.add_edge("hr_flow", END)
    workflow.add_edge("admin_flow", END)
    
    return workflow.compile()

# Create the compiled workflow
hrms_workflow = create_hrms_workflow()