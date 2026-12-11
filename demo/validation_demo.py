"""MCP tool input validation reference demo.

Plain Python, no external packages, no network calls.
Every tool, call, and value below is invented for
illustration. This is not ephe and it holds no real
tool or real record.
"""

TOOLS = {
    "summarize_text": {"text": str, "max_words": int},
    "get_weather": {"city": str},
    "convert_amount": {"amount": int, "currency": str},
}

SAMPLE_CALLS = [
    {"id": "call 1", "tool": "summarize_text", "args": {"text": "hello world from the demo", "max_words": 3}},
    {"id": "call 2", "tool": "get_weather", "args": {"city": "Paris"}},
    {"id": "call 3", "tool": "convert_amount", "args": {"amount": 100, "currency": "USD"}},
    {"id": "call 4", "tool": "summarize_text", "args": {"text": "hi"}},
    {"id": "call 5", "tool": "get_weather", "args": {"city": "Paris", "country": "FR"}},
    {"id": "call 6", "tool": "get_weather", "args": {"city": 123}},
    {"id": "call 7", "tool": "translate_text", "args": {"text": "hi"}},
    {"id": "call 2", "tool": "get_weather", "args": {"city": "London"}},
    {"id": "", "tool": "get_weather", "args": {"city": "Rome"}},
    {"id": "call 8", "tool": "summarize_text", "args": {"text": "ok", "max_words": "ten"}},
]


def run_tool(tool, args):
    if tool == "summarize_text":
        words = args["text"].split()
        return " ".join(words[: args["max_words"]])
    if tool == "get_weather":
        return f"invented weather for {args['city']}"
    if tool == "convert_amount":
        return f"{args['amount']} {args['currency']}"
    return ""


def check_calls(calls):
    accepted = []
    rejections = []
    seen_ids = set()
    results = {}

    for call in calls:
        call_id = call.get("id", "")
        if not call_id:
            rejections.append("missing identifier")
            continue
        if call_id in seen_ids:
            rejections.append("duplicate item")
            continue
        tool = call.get("tool")
        if tool not in TOOLS:
            rejections.append("unknown tool")
            continue
        spec = TOOLS[tool]
        args = call.get("args", {})
        if any(name not in args for name in spec):
            rejections.append("missing input")
            continue
        if any(name not in spec for name in args):
            rejections.append("unknown input")
            continue
        if any(not isinstance(args[name], kind) or isinstance(args[name], bool) for name, kind in spec.items()):
            rejections.append("wrong type")
            continue
        seen_ids.add(call_id)
        accepted.append(call)
        results[call_id] = run_tool(tool, args)

    return {
        "received": len(calls),
        "accepted": len(accepted),
        "rejections": sorted(rejections),
        "results": results,
    }


def main():
    result = check_calls(SAMPLE_CALLS)

    print("MCP tool input validation reference demo")
    print("All sample tools and calls are invented.")
    print(f"Calls received: {result['received']}")
    print(f"Calls accepted: {result['accepted']}")
    print(f"Rejection reasons: {', '.join(result['rejections'])}")
    for call_id in sorted(result["results"]):
        print(f"{call_id}: {result['results'][call_id]}")

    assert result["received"] == 10
    assert result["accepted"] == 3
    assert result["rejections"] == [
        "duplicate item",
        "missing identifier",
        "missing input",
        "unknown input",
        "unknown tool",
        "wrong type",
        "wrong type",
    ]
    assert result["results"]["call 1"] == "hello world from"
    assert result["results"]["call 2"] == "invented weather for Paris"
    assert result["results"]["call 3"] == "100 USD"

    print("All checks passed.")


if __name__ == "__main__":
    main()
