# AI Agent — boot.dev learning project

A minimal AI coding agent built with Python and the Gemini API, as part of the [boot.dev](https://boot.dev) curriculum.

The agent takes a natural language prompt, calls tools in a loop to gather context and take actions, then returns a final response — similar to how tools like Cursor or Devin work under the hood.

## How it works

The agent runs a loop (up to 20 iterations) where each turn:
1. Sends the conversation history to Gemini
2. Executes any tool calls the model requests
3. Appends results back to the conversation
4. Breaks when the model produces a final text response

### Available tools

| Tool | Description |
|---|---|
| `get_files_info` | List files and directories |
| `get_file_content` | Read a file's content |
| `run_python_file` | Execute a Python file |
| `write_file` | Write or overwrite a file |

The agent operates on the `calculator/` directory as its working directory — it can read, fix, and run the calculator codebase.

## Setup

```bash
cp .env.example .env
# Add your Gemini API key to .env
```

```bash
uv run main.py "your prompt here"
uv run main.py "your prompt here" --verbose
```

## Examples

```bash
uv run main.py "how does the calculator render results to the console?"
uv run main.py "there's a bug in the calculator, fix it and verify it works"
```

## Requirements

- Python 3.14+
- [uv](https://docs.astral.sh/uv/)
- A [Gemini API key](https://aistudio.google.com/apikey)
