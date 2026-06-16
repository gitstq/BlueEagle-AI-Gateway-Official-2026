"""
蓝鹰AI网关 (BlueEagle AI Gateway) - Python 调用示例
Official Site: https://ahg.codes
Base URL: https://ahg.codes/v1
"""

from openai import OpenAI

# ============================================
# 配置 | Configuration
# ============================================
API_KEY = "YOUR_API_KEY"  # 替换为你的API Key | Replace with your API Key
BASE_URL = "https://ahg.codes/v1"

# 初始化客户端 | Initialize client
client = OpenAI(
    api_key=API_KEY,
    base_url=BASE_URL
)


# ============================================
# 示例1：基础对话 | Basic Chat Completion
# ============================================
def basic_chat():
    """基础对话示例"""
    response = client.chat.completions.create(
        model="gpt-4o",  # 支持: gpt-4o, claude-4-sonnet, gemini-2.5-pro 等
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": "你好，请介绍一下蓝鹰AI网关的核心优势。"}
        ],
        temperature=0.7,
        max_tokens=1024
    )
    print("回复内容:", response.choices[0].message.content)
    print("消耗Token:", response.usage)
    return response


# ============================================
# 示例2：流式输出 | Streaming Response
# ============================================
def streaming_chat():
    """流式输出示例"""
    stream = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "user", "content": "请用中文写一首关于AI的诗。"}
        ],
        stream=True,
        temperature=0.8
    )
    print("流式输出: ", end="")
    for chunk in stream:
        if chunk.choices[0].delta.content:
            print(chunk.choices[0].delta.content, end="", flush=True)
    print()


# ============================================
# 示例3：多模型切换 | Multi-Model Switching
# ============================================
def multi_model_demo():
    """多模型切换示例 - 展示零代码迁移"""
    models = [
        "gpt-4o",           # OpenAI GPT-4o
        "gpt-4o-mini",      # OpenAI GPT-4o-mini
        "claude-4-sonnet",  # Anthropic Claude 4 Sonnet
        "gemini-2.5-pro",   # Google Gemini 2.5 Pro
    ]

    for model in models:
        print(f"\n--- 使用模型: {model} ---")
        response = client.chat.completions.create(
            model=model,
            messages=[
                {"role": "user", "content": "用一句话介绍你自己。"}
            ],
            max_tokens=100
        )
        print(f"回复: {response.choices[0].message.content}")


# ============================================
# 示例4：函数调用 | Function Calling
# ============================================
def function_calling_demo():
    """函数调用示例"""
    tools = [
        {
            "type": "function",
            "function": {
                "name": "get_weather",
                "description": "获取指定城市的天气信息",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "city": {
                            "type": "string",
                            "description": "城市名称"
                        }
                    },
                    "required": ["city"]
                }
            }
        }
    ]

    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "user", "content": "北京今天天气怎么样？"}
        ],
        tools=tools,
        tool_choice="auto"
    )
    print("函数调用结果:", response.choices[0].message)


# ============================================
# 运行 | Run
# ============================================
if __name__ == "__main__":
    print("=" * 50)
    print("蓝鹰AI网关 Python 调用示例")
    print("BlueEagle AI Gateway - Python Example")
    print("官方网站: https://ahg.codes")
    print("=" * 50)

    # 运行基础对话
    basic_chat()

    # 取消注释以运行其他示例
    # streaming_chat()
    # multi_model_demo()
    # function_calling_demo()
