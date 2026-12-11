# Demo: MCP tool input validation

A small reference demo in plain Python. It needs no external packages, makes no network calls, and reads no file from disk. Every tool, call, and value in it is invented for illustration.

## How to run it

Run this command from the demo folder:

    python3 validation_demo.py

## What it does

1. It receives 10 invented calls, each with an identifier, a tool name, and arguments.
2. Intake rejects a duplicate item, a missing identifier, a missing input, an unknown input, an unknown tool, and two calls with a wrong type value, which leaves 3 accepted calls.
3. Each accepted call is checked against the declared spec for its tool, where every input has one stated type.
4. Only accepted calls run, and the demo prints the result of each one under its identifier.
5. It prints the counts for the set and the full list of rejection reasons.

## Expected result

Three calls are accepted and run. The summary for the first call reads hello world from, the second reads invented weather for Paris, and the third reads 100 USD. The script ends by printing that all checks passed, and it raises an error instead if any built in check fails.

## What it is not

This is a reference demo of a pattern, not ephe and not a real MCP server. The tool specs are illustrative values chosen for the sample. It holds no real tool, no real call, and no measurement from any workplace.
