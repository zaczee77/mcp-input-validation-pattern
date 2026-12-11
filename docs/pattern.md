# Pattern note: validation belongs at the boundary

## Why check before the tool runs

A tool is written to do its work, not to guess what a caller meant. When validation lives inside each tool, every tool repeats the same checks in its own way, and the same bad call produces different errors depending on which tool received it. When validation lives at the boundary, one check serves every tool, the error language stays consistent, and a tool only ever sees input it can actually use.

That placement also protects the result. A call that ran on guessed input can return a plausible looking answer built on a wrong value. A call rejected at intake returns no answer at all, which is the honest outcome for input that was never valid.

## Why each rejection needs its own name

Missing input, unknown input, and wrong type call for different fixes. A missing input means the caller left something out. An unknown input often means the caller is working from an older or different spec. A wrong type means the value exists but cannot be used as declared. Collapsing all three into one generic invalid message forces the caller to guess which fix to make, and many callers will simply retry the same call.

The same reasoning applies to a missing identifier, a duplicate item, and an unknown tool. A call that cannot be named once cannot be tracked once, and a call to a tool that does not exist has no spec to check against, so both belong at intake before any type check.

## Why not coerce quietly

It is tempting to turn the string ten into the number ten and move on. Quiet coercion hides caller bugs, and it can change meaning in cases where the string and the number are not the same thing. Strict checking keeps the contract visible: the declared type is the type the caller must send. Where a platform chooses to accept more than one type, that choice belongs in the declaration itself, stated openly, not in a silent fix at runtime.

## What the demo models

1. A declared spec for three invented tools, each input with one type.
2. Intake validation for identifier, duplicate, known tool, missing input, unknown input, and value type.
3. Execution only for calls that pass every check.
4. Results recorded under the call identifier.

## What the demo does not model

1. Richer types. The demo checks plain Python types only. A real spec may need ranges, allowed values, and nested objects.
2. Optional inputs. Every declared input in the demo is required. A real platform would mark some inputs optional in the declaration.
3. Live transport. The demo receives calls as Python dictionaries in memory. A real MCP platform receives them over its protocol from a live caller.
4. Error delivery. The demo collects rejection names in a list. A real platform returns a structured error to the caller.

## Grounding

The pattern is drawn from ephe, the MCP platform work of Nirmeet Rao, where tools are exposed for language models to call. The tools, calls, and values in the demo are invented for illustration. They are not tools, calls, or measurements from any real system.
