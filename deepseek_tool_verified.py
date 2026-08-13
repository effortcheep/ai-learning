"""生产版工具调用：课程验证器 + DeepSeek 驱动，含错误恢复循环。
验证失败不崩溃，作为 observation 回传给模型让它重试。
"""

from openai import OpenAI
import os, json

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "classify",
            "description": "Classify a status as one of the allowed labels.",
            "parameters": {
                "type": "object",
                "properties": {
                    "status": {"type": "string",
                               "enum": ["open", "closed", "pending"]},
                },
                "required": ["status"],
            },
        },
    },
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
]


def validate(args: dict, schema: dict) -> tuple[dict, list[str]]:
    errors: list[str] = []
    props = schema.get("properties", {})
    required = schema.get("required", [])
    out: dict = {}
    for name in required:
        if name not in args:
            errors.append(f"missing required: {name}")
    for name, value in args.items():
        prop = props.get(name)
        if prop is None:
            errors.append(f"unknown field: {name}")
            continue
        if prop.get("type") == "string":
            if not isinstance(value, str):
                errors.append(f"{name}: expected string, got {type(value).__name__}")
                continue
            if "enum" in prop and value not in prop["enum"]:
                errors.append(f"{name}: {value!r} not in {prop['enum']}")
                continue
        out[name] = value
    return out, errors


SCHEMAS = {
    "classify": {"type": "object",
                 "properties": {"status": {"type": "string",
                                           "enum": ["open", "closed", "pending"]}},
                 "required": ["status"]},
    "add": {"type": "object",
            "properties": {"a": {"type": "integer"}, "b": {"type": "integer"}},
            "required": ["a", "b"]},
}


def dispatch(name: str, args: dict) -> tuple[str, bool, str]:
    """返回 (content, ok, error)。验证失败不 raise。"""
    validated, errors = validate(args, SCHEMAS[name])
    if errors:
        return "", False, "validation error: " + "; ".join(errors)
    if name == "classify":
        return f"classified as {validated['status']}", True, ""
    if name == "add":
        return str(validated["a"] + validated["b"]), True, ""
    return "", False, f"unknown tool {name}"


def run(user_query: str, max_turns: int = 5) -> str:
    client = OpenAI(api_key=os.environ["DEEPSEEK_API_KEY"],
                    base_url="https://api.deepseek.com")
    messages = [{"role": "user", "content": user_query}]
    for _ in range(max_turns):
        response = client.chat.completions.create(
            model="deepseek-chat", messages=messages, tools=TOOLS)
        msg = response.choices[0].message
        if not msg.tool_calls:
            return msg.content or ""
        for call in msg.tool_calls:
            name = call.function.name
            args = json.loads(call.function.arguments)
            content, ok, err = dispatch(name, args)
            status = "OK " if ok else "ERR"
            print(f"  [{status} {name}({args}) -> {content or err}]")
            messages.append({
                "role": "assistant",
                "tool_calls": [{"id": call.id, "type": "function",
                                "function": {"name": name,
                                             "arguments": call.function.arguments}}],
            })
            messages.append({"role": "tool", "tool_call_id": call.id, "content": content or err})
    return "max_turns exhausted"


if __name__ == "__main__":
    print("1) 正常路径：")
    print(run("把订单分类为进行中，用工具"))
    print()
    print("2) 多步：先算 1234+5678，再算 88 的相反数加法（需要两次工具）")
    print(run("用工具算 1234 + 5678，然后告诉我结果"))
