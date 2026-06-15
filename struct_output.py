from initModel import local_model           # 本地 Qwen 大模型实例
from pydantic import BaseModel, Field       # BaseModel: 定义数据结构 / Field: 字段描述，会转为 JSON Schema
from pprint import pprint                   # 美化打印，自动换行缩进
from typing import TypedDict, Annotated     # TypedDict: 轻量结构化类型 / Annotated: 为类型附加元数据

# LangChain 结构化输出（Structured Output）：
# 用 Pydantic 模型定义输出 Schema，通过 with_structured_output() 将
# 字段和 description 转为 JSON Schema 发给大模型，模型按要求返回 JSON，
# LangChain 自动解析为 Pydantic 实例，字段可直接点语法取值，无需手写 prompt 或解析 JSON。


json_schema = {
    "title": "deposit",
    "type": "object",
    "description":"问题的详细解释",
    "properties": {
        "input_content":  {"type": "string", "description": "把输入的问题再次输出一遍"},
        "output_content": {"type": "string", "description": "模型回复的内容"},
    },
    "required": ["input_content", "output_content"],
}
class text_content_responed(BaseModel):
    """模型返回的结构化输出格式，字段名和描述会被转为 JSON Schema 约束模型输出"""
    # 用户输入的问题原文
    input_content: str = Field(description="输入")
    # 模型生成的回答内容
    output_content: str = Field(description="回复内容")


#
# structured_model = local_model.with_structured_output(text_content_responed)
# structured_model_1=local_model.with_structured_output(json_schema)
#
# resp = structured_model.invoke("金矿是什么")
# resp2=structured_model_1.invoke("斑岩型铜矿是什么")
#
#
#
# # 循环打印每个字段，用 Field 中的 description 作为中文标题
# for field_name, value in resp.model_dump().items():
#     label = text_content_responed.model_fields[field_name].description  # 从类上取 Field 描述
#     print(f"【{label}】")
#     pprint(value)
#
#
# for field_name, value in resp2.items():
#     label = json_schema["properties"][field_name]["description"]  # 从 schema 本身取描述
#     print(f"【{label}】")
#     pprint(value)
