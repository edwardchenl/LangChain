from langchain_openai import ChatOpenAI

# 初始化模型
llm = (
    model="qwen3.5:0.8b",          # 这里填你在 Ollama 里 pull 过的模型名
    base_url="http://localhost:11434/v1", # 关键：指向 Ollama 的地址，记得加 /v1
    api_key="ollama",            # 关键：Ollama 不需要真实 key，填任意字符串即可（习惯填 'ollama'）
    temperature=0.7,
)

# 测试调用
response = llm.invoke("你好，请用一句话介绍大模型。")
print(response.content)