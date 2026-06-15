# 导入 DeepSeek 大模型客户端
from langchain_deepseek import ChatDeepSeek
from langchain_openai import ChatOpenAI
# 导入模型配置（API Key、模型名称、服务地址）
from ModelConfig import DEEPSEEK_MODEL, DEEPSEEK_API_KEY, DEEPSEEK_MODEL_url

# 初始化 DeepSeek 大模型实例
deepseek_llm = ChatDeepSeek(
    api_key=DEEPSEEK_API_KEY,
    base_url=DEEPSEEK_MODEL_url,
    model=DEEPSEEK_MODEL,
)

# 初始化本地 Qwen 模型（用 ChatOpenAI 直接控制参数）
local_model = ChatOpenAI(
    model="qwen2.5-vl-7b-instruct-abliterated",
    openai_api_key="not-needed",
    openai_api_base="http://127.0.0.1:1234/v1",
)










