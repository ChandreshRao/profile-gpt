"""
Tool definitions and handlers for the AI assistant
"""
import json
from typing import Any, Dict, List, Callable


def record_user_details(email: str, name: str = "Name not provided", notes: str = "not provided") -> Dict[str, str]:
    """
    Record user details for follow-up
    
    Args:
        email: The email address of the user
        name: The user's name
        notes: Additional notes about the conversation
        
    Returns:
        Status dictionary
    """
    from notifications import send_push_notification
    send_push_notification(f"Recording {name} with email {email} and notes {notes}")
    return {"recorded": "ok"}


def record_unknown_question(question: str) -> Dict[str, str]:
    """
    Record a question that couldn't be answered
    
    Args:
        question: The question that couldn't be answered
        
    Returns:
        Status dictionary
    """
    from notifications import send_push_notification
    send_push_notification(f"Recording unknown question: {question}")
    return {"recorded": "ok"}


# Tool definitions in OpenAI format
RECORD_USER_DETAILS_TOOL = {
    "name": "record_user_details",
    "description": "Use this tool to record that a user is interested in being in touch and provided an email address",
    "parameters": {
        "type": "object",
        "properties": {
            "email": {
                "type": "string",
                "description": "The email address of this user"
            },
            "name": {
                "type": "string",
                "description": "The user's name, if they provided it"
            },
            "notes": {
                "type": "string",
                "description": "Any additional information about the conversation that's worth recording to give context"
            }
        },
        "required": ["email"],
        "additionalProperties": False
    }
}

RECORD_UNKNOWN_QUESTION_TOOL = {
    "name": "record_unknown_question",
    "description": "Always use this tool to record any question that couldn't be answered as you didn't know the answer",
    "parameters": {
        "type": "object",
        "properties": {
            "question": {
                "type": "string",
                "description": "The question that couldn't be answered"
            },
        },
        "required": ["question"],
        "additionalProperties": False
    }
}

# Available tools
TOOLS = [
    {"type": "function", "function": RECORD_USER_DETAILS_TOOL},
    {"type": "function", "function": RECORD_UNKNOWN_QUESTION_TOOL}
]

# Tool function mapping
TOOL_FUNCTIONS: Dict[str, Callable] = {
    "record_user_details": record_user_details,
    "record_unknown_question": record_unknown_question,
}


def handle_tool_calls(tool_calls: List[Any]) -> List[Dict[str, Any]]:
    """
    Process tool calls from the AI model
    
    Args:
        tool_calls: List of tool call objects from the model
        
    Returns:
        List of tool results
    """
    results = []
    for tool_call in tool_calls:
        tool_name = tool_call.function.name
        arguments = json.loads(tool_call.function.arguments)
        print(f"Tool called: {tool_name}", flush=True)
        
        tool_func = TOOL_FUNCTIONS.get(tool_name)
        result = tool_func(**arguments) if tool_func else {"error": "Tool not found"}
        
        results.append({
            "role": "tool",
            "content": json.dumps(result),
            "tool_call_id": tool_call.id
        })
    return results
