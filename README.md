# AI Agent (Using Gemini API)

A simple CLI coding agent powered by Gemini 2.5 Flash. Give it a prompt and it autonomously reads files, writes code, and runs Python scripts to complete the task.

## Tools available to the agent

- `get_files_info` — list files in a directory
- `get_file_content` — read a file's contents
- `write_file` — create or overwrite a file
- `run_python_file` — execute a Python file and return output

## Setup

1. Clone the repo and install dependencies with [uv](https://github.com/astral-sh/uv):
   ```bash
   uv sync
   ```

2. Create a `.env` file with your Gemini API key:
   ```
   GEMINI_API_KEY=your_key_here
   ```

## Usage

```bash
uv run main.py "your prompt here"
```

Add `--verbose` to see token counts and function call results:

```bash
uv run main.py "fix the bug in calculator/main.py" --verbose
```

## Example

```bash
uv run main.py "look at the calculator directory and run the tests"
```

The agent will inspect the files, make any needed changes, and run `tests.py` — looping until done (up to 20 iterations).
