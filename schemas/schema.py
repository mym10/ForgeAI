# define 6 data types - 
# ToolCall✅
# Step✅
# Plan
# StepResult
# TaskResult
# ToolSchema
# 3 enums - 
# ToolName✅
# StepStatus✅
# TaskStatus

from dataclasses import dataclass
from dataclasses import dataclass, field
import uuid

class ToolName:
    # registry of all the toold available
    READ_FILE= "read_file"
    WRITE_FILE= "write_file"
    SHELL= "shell"
    WEB_SEARCH= "web_search"
    WEB_FETCH= "web_fetch"
    LINT_CODE= "lint_code"
    FORMAT_CODE= "format_code"
    DELETE_FILE= "delete_file"
    APPEND_FILE= "append_file"

class StepStatus:
    # lifecycle of a step
    PENDING= "pending"
    RUNNING= "running"
    DONE= "done"
    FAILED= "failed"
    SKIPPED= "skipped"

# -------------------------------------------------------------------------------

@dataclass
class ToolCall:
    # planner invokes a tool with a name and arguments
    # example: ToolCall(tool:ToolName.READ_FILE, args={"file_path": "main.py"})
    tool: ToolName
    args: dict

    def to_dict(self): # Object → Dictionary
        return {"tool": self.tool.value, "args":self.args}
    
    @classmethod
    def from_dict(cls, data: dict) -> "ToolCall": # Dictionary → Object
        return cls(tool=ToolName(data["tool"]), args=data.get("args", {}))
    
@dataclass
class Step:
    # what does each action do
    # step id
    # takes description
    # tool call: ToolCall
    # list of other step ids it depends on
    # step status : StepStatus
    id: str = field(default_factory=lambda: f"step_{uuid.uuid4().hex[:8]}")
    description: str
    tool_call: ToolCall
    depends_on: list[str] = field(default_factory=list)
    max_retries: int = 1
    step_status: StepStatus = field(default=StepStatus.PENDING)

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "description": self.description,
            "tool_call": self.tool_call.to_dict(),
            "depends_on": self.depends_on,
            "max_retries": self.max_retries,
            "status": self.status.value,
        }

    @classmethod
    def from_dict(cls, data:dict) -> "Step":
        return cls (
            id=data["id"],
            description=data["description"],
            tool_call=ToolCall.from_dict(data["tool_call"]),
            depends_on=data.get("depends_on", []),
            max_retries=data.get("max_retries", 1),
            status=StepStatus(data.get("status", "pending")),
        )
