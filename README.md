# LangChain Practice

A collection of small, day-by-day Python examples for learning how to call Google Gemini chat models with LangChain.

## Examples

| Folder | File | What it demonstrates |
| --- | --- | --- |
| `day-1` | `bascis.py` | Sends a plain-text prompt to a Gemini model and prints its response. |
| `day-2` | `chatmodel.py` | Builds a conversation from system and human messages, invokes the model, and prints its reply. |

Both examples load `GOOGLE_API_KEY` from a local `.env` file and use the `gemini-3.5-flash-lite` model through `ChatGoogleGenerativeAI`.

## Requirements

- Python 3.10 or later
- A Google Gemini API key
- The Python packages `langchain-google-genai` and `python-dotenv`

## Setup

Run these commands from the repository root in PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install langchain-google-genai python-dotenv
```

If PowerShell prevents activation, you can run the environment's Python directly:

```powershell
.\.venv\Scripts\python.exe -m pip install langchain-google-genai python-dotenv
```

Create a `.env` file in the repository root with your API key:

```dotenv
GOOGLE_API_KEY=your_google_gemini_api_key
```

Keep the key private. Do not commit `.env` or paste the key into source files. The repository's `.gitignore` excludes `.env`.

## Run an example

From the repository root, with the virtual environment active:

```powershell
python .\day-1\bascis.py
python .\day-2\chatmodel.py
```

Each script sends a request to the Gemini API and prints the model's response. An internet connection and a valid API key are required.

## What the examples do

### Day 1: a direct prompt

`day-1/bascis.py` loads environment variables, initializes `ChatGoogleGenerativeAI`, and invokes it with the prompt `"Hello! What's LangChain?"`.

### Day 2: chat messages

`day-2/chatmodel.py` creates a `SystemMessage` to set the assistant's behavior and a `HumanMessage` containing the user's greeting. It passes both messages to the chat model and prints the reply.

## Troubleshooting

- **Missing API key or authentication error:** Check that `.env` is in the repository root and contains `GOOGLE_API_KEY=...` with a valid key.
- **Module not found:** Activate the virtual environment used for installation, or install the packages with that environment's Python executable.
- **Model or API error:** Confirm the configured model is available to your Google AI account and that your API key has access to it.
- **Network error:** Check your internet connection and try the command again.

## Project layout

```text
langchain-practice/
├── day-1/
│   └── bascis.py
├── day-2/
│   └── chatmodel.py
├── .env                 # Local API key; do not commit
└── README.md
```
