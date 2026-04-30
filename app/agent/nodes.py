from langchain_ollama import ChatOllama
from .prompts import SYSTEM_PROMPT
import json
from ..tools.studentTools import *
from ..tools.teacherTools import *
import re
from langgraph.prebuilt import ToolNode
from langchain_core.messages import SystemMessage

llm = ChatOllama(model="qwen3.5:2b")

tools = [
    create_student_tool,
    get_student_tool,
    update_student_tool,
    delete_student_tool,
    create_teacher_tool,
    get_teacher_tool,
    update_teacher_tool,
    delete_teacher_tool
]

llm_with_tools = llm.bind_tools(tools)
tool_node = ToolNode(tools)

system_message = SystemMessage(
    content="You are a helpful assistant for helping crud operations in a school."
)

def decide_and_call_tool(state):
    response = llm_with_tools.invoke([system_message] + state["messages"])

    print("LLM RESPONSE:", response)

    return {
        "messages": [response]
    }