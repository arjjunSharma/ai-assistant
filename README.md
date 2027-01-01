# AI Assistant

A small command-line assistant built with the OpenAI Python SDK. It keeps a conversation history and can call tools to check the current time, look up weather, and estimate your city from your IP address.

## Requirements

- Python 3.9 or newer
- An API key and model name for an OpenAI-compatible chat completions endpoint
- Internet access for the model endpoint and the weather and city lookup tools

## Setup

Clone or download the project, then create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

On Windows PowerShell, activate it with:

```powershell
.venv\Scripts\Activate.ps1
```

Install the dependencies:

```bash
pip install openai python-dotenv requests
```

Create a `.env` file in the project directory:

```dotenv
BASE_URL=https://your-provider.example/v1
API_KEY=your-api-key
MODEL=your-model-name
```

Use the base URL, key, and model name provided by your model provider. `BASE_URL` should be the endpoint base expected by the OpenAI SDK.

## Run

```bash
python ai-assistant.py
```

Type a question at the `You:` prompt. Enter `exit` to quit. The assistant can decide to call one or more of its registered tools while answering. It allows up to 10 model/tool steps for each user request.

## Available tools

| Tool | What it does |
| --- | --- |
| `get_current_time` | Returns the machine's local date and time. |
| `get_weather` | Fetches a current text weather report for a supplied location using wttr.in. |
| `get_user_city` | Looks up an approximate city from the public IP using ipinfo.io; returns `Unknown` if lookup fails. |

Weather and city lookups send requests to third-party services. The city lookup shares the request's public IP with ipinfo.io.

## Project files

- `ai-assistant.py` — interactive chat loop, model requests, and tool-call handling.
- `tools.py` — tool implementations and the tool schemas exposed to the model.

## Configuration notes

The program loads configuration from `.env` using `python-dotenv`. Keep API credentials private and do not commit `.env` to version control. If the model provider does not support OpenAI-compatible tool calls, the assistant's tools may not work.
