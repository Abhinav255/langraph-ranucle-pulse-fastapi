import pytest
import json
from app.tools.apply_leave import ApplyLeaveTool
from app.tools.get_leave_balance import GetLeaveBalanceTool
from app.tools.attendance_summary import AttendanceSummaryTool

def test_apply_leave_tool():
    """Test apply leave tool"""
    tool = ApplyLeaveTool(user_id="test_user")
    result = tool._run(
        leave_type="annual",
        start_date="2024-01-15",
        end_date="2024-01-17",
        reason="Vacation"
    )
    
    data = json.loads(result)
    assert data["success"] is True
    assert "message" in data

def test_get_leave_balance_tool():
    """Test get leave balance tool"""
    tool = GetLeaveBalanceTool(user_id="test_user")
    result = tool._run()
    
    data = json.loads(result)
    assert data["success"] is True
    assert "balance" in data

def test_attendance_summary_tool():
    """Test attendance summary tool"""
    tool = AttendanceSummaryTool(user_id="test_user")
    result = tool._run(days=30)
    
    data = json.loads(result)
    assert data["success"] is True
    assert "summary" in data