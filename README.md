# First AI

A command-line AI agent built with Python that uses an LLM to interact with files and execute Python programs through function calling.

The project uses the OpenAI Python SDK with [OpenRouter](https://openrouter.ai/) to communicate with an AI model. The agent can determine which tools it needs, execute them, and use their results to continue working toward a response.

## Features

The agent currently supports the following tools:

- **Get Files Info** – Lists files and directories within the working directory.
- **Get File Content** – Reads the contents of a file.
- **Write File** – Creates or overwrites files.
- **Run Python File** – Executes Python files with optional command-line arguments.

The agent uses an iterative loop to process tool calls and generate a final response, with a maximum of 20 iterations per request.

## Requirements

- Python 3.13 or later
- [uv](https://docs.astral.sh/uv/)
- An [OpenRouter API key](https://openrouter.ai/)

## Setup

1. Clone the repository:

   ```bash
   git clone https://github.com/nathanielDaley/first-ai.git
   cd first-ai
   ```

2. Install dependencies:

   ```bash
   uv sync
   ```

3. Create a `.env` file in the project root and add your OpenRouter API key:

   ```env
   OPENROUTER_API_KEY=your_api_key_here
   ```

## Usage

Run the agent with a prompt:

```bash
uv run main.py "How does the calculator render results to the console?"
```

Enable verbose output to see additional information, including token usage and tool results:

```bash
uv run main.py "List the files in the calculator directory" --verbose
```

## Project Structure

```text
first-ai/
├── calculator/              # Agent working directory
├── functions/               # Tool implementations
│   ├── get_files_info.py
│   ├── get_file_content.py
│   ├── write_file.py
│   └── run_python_file.py
├── call_function.py         # Tool registration and execution
├── main.py                  # Agent entry point and execution loop
├── prompts.py               # System prompt
├── test_get_file_content.py
├── test_get_files_info.py
├── test_run_python_file.py
├── test_write_file.py
├── pyproject.toml
└── uv.lock
```

## Running Tests

Run the test suite with:

```bash
uv run pytest
```

## Technologies

- Python
- OpenAI Python SDK
- OpenRouter API
- python-dotenv
- uv

## Project Background

This project was built as part of the [Boot.dev](https://www.boot.dev/) backend development curriculum to explore LLM-powered agents, function calling, and interacting with the filesystem through Python.
