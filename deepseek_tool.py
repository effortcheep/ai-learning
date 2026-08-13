"""用 DeepSeek 驱动的真实工具调用循环。
课程 tool_use.py 的注册表 + DeepSeek API：模型自己决定调哪个工具。
"""

from openai import OpenAI
import os, json

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "add",
            "description": "Add two integers a and b. Use for any integer addition.",
            "parameters": {
                "type": "object",
                "properties": {
                    "a": {"type": "integer"},
                    "b": {"type": "integer"},
                },
                "required": ["a", "b"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "multiply",
            "description": "Multiply two integers a and b. Prefer multiplication over looped addition.",
            "parameters": {
                "type": "object",
                "properties": {
                    "a": {"type": "integer"},
                    "b": {"type": "integer"},
                },
                "required": ["a", "b"],
            },
        },
    },
]


def add(a: int, b: int) -> str:
    return str(a + b)


def multiply(a: int, b: int) -> str:
    return str(a * b)


def dispatch(name: str, args: dict) -> str:
    if name == "add":
        return add(args["a"], args["b"])
    if name == "multiply":
        return multiply(args["a"], args["b"])
    return f"error: unknown tool {name}"


def run(user_query: str) -> str:
    client = OpenAI(api_key=os.environ["DEEPSEEK_API_KEY"],
                    base_url="https://api.deepseek.com")
    messages = [{"role": "user", "content": user_query}]
    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=messages,
        tools=TOOLS,
    )
    msg = response.choices[0].message

    if not msg.tool_calls:
        return msg.content or ""

    for call in msg.tool_calls:
        name = call.function.name
        args = json.loads(call.function.arguments)
        result = dispatch(name, args)
        print(f"[{name}({args}) -> {result}]")
        messages.append({
            "role": "assistant",
            "tool_calls": [{"id": call.id, "type": "function",
                            "function": {"name": name, "arguments": call.function.arguments}}],
        })
        messages.append({
            "role": "tool",
            "tool_call_id": call.id,
            "content": result,
        })

    final = client.chat.completions.create(
        model="deepseek-chat", messages=messages, tools=TOOLS)
    return final.choices[0].message.content or ""


if __name__ == "__main__":
    print("问题: 用工具算出 123 + 456 然后告诉我结果")
    print("答案:", run("请用工具算出 123 + 456，然后告诉我结果。"))
    print()
    print("问题: 什么工具都不许用，直接回答 7 乘以 8 等于多少")
    print("答案:", run("直接回答 7 乘以 8 等于多少，不要调用任何工具。"))