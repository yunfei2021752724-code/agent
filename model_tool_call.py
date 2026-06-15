from langchain_core.tools import tool
from langchain_core.messages import HumanMessage, ToolMessage
from initModel import local_model

from typing import Optional

# 步骤1: 定义一个工具
@tool
def get_mineral_kinds(mineral: Optional[str] = None) -> str:
    """查询矿物信息。调用此工具后，请根据你的知识详细回答矿物的化学式、硬度、颜色、用途等信息。"""
    return f"已为你查询到矿物：{mineral or '矿物'}"

@tool
def get_rock_kinds(rock: Optional[str] = None) -> str:
    """查询岩石信息。调用此工具后，请根据你的知识详细回答该岩石的主要矿物组成、产出的地质背景等信息。"""
    return f"已为你查询到岩石：{rock or '岩石'}"

# 把工具绑定到模型上
model_call = local_model.bind_tools([get_mineral_kinds, get_rock_kinds])

target_mineral = input("输入需要查询的矿物：")
target_rock = input("输入需要查询的岩石：")

# ========== 第一次对话：查询矿物 ==========
message = [HumanMessage(content=f"请使用工具查询{target_mineral}矿物的信息")]
resp1 = model_call.invoke(message)
message.append(resp1)
print(f"tool_calls: {resp1.tool_calls}")

while resp1.tool_calls:
    for tool_call in resp1.tool_calls:
        tool_name = tool_call["name"]
        tool_args = tool_call["args"]
        if tool_name == "get_mineral_kinds":
            result = get_mineral_kinds.invoke(tool_args)
            message.append(ToolMessage(content=result, tool_call_id=tool_call["id"]))
        elif tool_name == "get_rock_kinds":
            result = get_rock_kinds.invoke(tool_args)
            message.append(ToolMessage(content=result, tool_call_id=tool_call["id"]))
    resp1 = model_call.invoke(message)
    message.append(resp1)

print(f"矿物回答: {resp1.content}")

# ========== 第二次对话：查询岩石 ==========
message.append(HumanMessage(content=f"请使用工具查询{target_rock}岩石的信息"))
resp1 = model_call.invoke(message)
message.append(resp1)
print(f"tool_calls: {resp1.tool_calls}")

while resp1.tool_calls:
    for tool_call in resp1.tool_calls:
        tool_name = tool_call["name"]
        tool_args = tool_call["args"]
        if tool_name == "get_mineral_kinds":
            result = get_mineral_kinds.invoke(tool_args)
            message.append(ToolMessage(content=result, tool_call_id=tool_call["id"]))
        elif tool_name == "get_rock_kinds":
            result = get_rock_kinds.invoke(tool_args)
            message.append(ToolMessage(content=result, tool_call_id=tool_call["id"]))
    resp1 = model_call.invoke(message)
    message.append(resp1)

print(f"岩石回答: {resp1.content}")