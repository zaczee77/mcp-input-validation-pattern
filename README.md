# MCP tool input validation pattern

A pattern note and a small runnable reference demo for checking tool call inputs against a declared spec before any tool runs. The pattern is drawn from ephe, the MCP platform work of Nirmeet Rao, where tools are exposed for language models to call and where a call that arrives with the wrong shape should fail clearly at the boundary rather than fail inside the tool. This repository shows one small mechanism that supports that kind of platform, which is strict input validation at intake.

## The problem

A language model can call a tool with a missing field, a field the tool never declared, or a value of the wrong type. If the tool runs anyway, the error surfaces late, often as a confusing result or a silent guess. The caller learns nothing useful, and the platform cannot tell a bad call from a bad tool.

The fix is to declare what each tool accepts and to check every call against that declaration before execution. Missing input, unknown input, and wrong type are different problems, and naming each one plainly helps the caller fix the call in one pass.

## What the pattern requires

1. Every tool declares its inputs and the type of each input in one place.
2. Every call carries an identifier, a tool name, and its arguments.
3. Intake rejects a call with no identifier as a missing identifier, a repeated identifier as a duplicate item, and a tool the platform does not know as an unknown tool.
4. Intake rejects a call that omits a declared input as a missing input, a call that adds an undeclared input as an unknown input, and a call whose value does not match the declared type as a wrong type.
5. Only a call that passes every check runs, and its result is recorded under its identifier.

## What the demo in this repository does

The demo folder contains a small reference demo in plain Python with no external packages and no network calls. It feeds 10 invented calls into the check. Three calls are accepted and run, and seven are rejected for six named reasons, with wrong type appearing twice. All of its built in checks pass.

The docs folder holds the pattern note: why validation belongs at the boundary, why each rejection needs its own name, and what the demo does and does not model.

## What this is not

This demo is not ephe and it is not a real MCP server. It works on invented calls in memory only, holds no real tool and no real record, and reads no file from disk. The tool specs in the demo are illustrative values chosen for the sample, not specs from any real system. A real platform would add the steps this demo does not model, such as richer types, nested objects, and error messages returned to a live caller. None of those are modeled here.

## Links

1. ephe MCP platform case study: https://github.com/zaczee77/ephe-mcp-platform
2. Portfolio: https://nirmeetrao.com
3. GitHub: https://github.com/Zaczee77
4. LinkedIn: https://www.linkedin.com/in/nirmeet-rao
