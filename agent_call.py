from langchain.agents import create_agent
from langchain_core.messages import HumanMessage,AIMessage,ToolMessage
from langchain_core.messages.base import BaseMessage
from pydantic import BaseModel
from initModel import  local_model
from all_tools import *

class AgentStates(BaseModel):
    messages:list[BaseMessage]

get_data_info=create_agent(
    model=local_model,
    tools=[query_element_data, get_sample_info,list_elements_in_dataset],
    state_schema=AgentStates
)

# 先实际执行三个工具，拿真实结果
result_1 = query_element_data.invoke({"element": "Cu", "region": "西藏冈底斯"})
print(result_1)
result_2 = get_sample_info.invoke({"sample_id": "S001"})
result_3 = list_elements_in_dataset.invoke({"dataset": "西藏"})

get_data_info.invoke({  #type:ignore
    "messages": [
        HumanMessage(content="根据要求分析地球化学数据"),
        AIMessage(
            content="",
            tool_calls=[
                {"name": "query_element_data", "args": {"element": "Cu", "region": "西藏"}, "id": "001"},
                {"name": "get_sample_info", "args": {"sample_id": "S001"},"id": "002"},
                {"name": "list_elements_in_dataset","args": {"dataset": "西藏"},"id": "003"},
            ]
        ),
        ToolMessage(content=result_1, tool_call_id="001"),
        ToolMessage(content=result_2, tool_call_id="002"),
        ToolMessage(content=result_3, tool_call_id="003"),
    ]
})