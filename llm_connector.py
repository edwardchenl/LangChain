import traceback
from langchain_openai import ChatOpenAI

# 初始化模型
llm = ChatOpenAI(
    model="qwen3.5:0.8b",          # 这里填你在 Ollama 里 pull 过的模型名
    base_url="http://localhost:11434/v1", # 关键：指向 Ollama 的地址
    api_key="ollama",            # 关键：Ollama 不需要真实 key，填任意字符串即可（习惯填 'ollama'）
    temperature=0.7,
    request_timeout=60.0,  # 设置 60 秒超时，防止无限卡死
    max_retries=2
)

try:
    print("正在发送请求...")
    response = llm.invoke("你好")
    print(response.content)
except Exception as e:
    print("\n❌ 发生错误:")
    print(f"错误类型: {type(e).__name__}")
    print(f"错误信息: {e}")
    print("\n--- 详细堆栈 ---")
    traceback.print_exc() # 打印完整堆栈，看看到底卡在哪一行