# Atlas — Personal AI Assistant

Atlas is a lightweight personal AI assistant built with Python and Ollama.

I started Atlas as a practical project to explore how a local language model could be combined with useful everyday tools. The project gradually grew to include conversational AI, weather information, news search, currency conversion, personal memory, and simple note-taking.

The main goal was not to build a production-ready assistant, but to learn by building a complete working project and connecting different components together.

## Features

* **AI Chat** — Conversational interaction using a local Ollama model.
* **Weather** — Retrieves current weather information for a city.
* **News** — Searches recent news by topic through Google News RSS.
* **Currency Conversion** — Converts between supported currencies using the Frankfurter API.
* **User Memory** — Stores user-defined information such as names, interests, goals, and preferences.
* **Notes** — Saves simple text notes locally.

## Technologies

* Python
* Ollama
* Qwen 2.5 0.5B
* Requests
* Feedparser
* JSON
* Git / GitHub

## Project Structure

```text
Atlas/
├── ai.py             # Main application and assistant interface
├── weather.py        # Weather and geocoding functionality
├── news.py           # News search functionality
├── currency.py       # Currency conversion
├── memory.py         # User memory management
├── notes.py          # Local note-taking
├── .gitignore        # Keeps private/local files out of the repository
└── README.md
```

## How It Works

Atlas runs as a command-line application with a simple menu:

```text
1. Weather
2. News
3. Currency
4. Memory
5. Chat
6. Exit
```

The conversational part of Atlas runs locally through Ollama using the `qwen2.5:0.5b` model.

The project also includes a basic long-term memory system. User information can be stored locally and retrieved when needed.

For certain types of user statements, Atlas uses the local model to decide whether the information should be saved as long-term memory.

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/KarenSanam/Atlas.git
cd Atlas
```

### 2. Install dependencies

```bash
pip install requests feedparser ollama
```

### 3. Install Ollama

Install Ollama and make sure it is running on your computer.

Then download the model:

```bash
ollama pull qwen2.5:0.5b
```

### 4. Run Atlas

```bash
python ai.py
```

## Privacy

Atlas stores user memory and notes locally.

The following files are intentionally excluded from the repository:

```text
memory.json
user_memory.json
notes.txt
__pycache__/
```

These files are listed in `.gitignore` so personal information and temporary Python files are not accidentally published.

## External Services

Atlas currently uses:

* **Open-Meteo** — weather and geocoding data
* **Frankfurter** — currency exchange rates
* **Google News RSS** — news search
* **Ollama** — local AI model inference

The current weather and currency implementations do not require API keys.

## Current Limitations

Atlas is currently a command-line prototype rather than a production-ready application.

Some current limitations include:

* No graphical or web interface
* Basic natural-language command handling
* Basic long-term memory management
* Requires a locally installed Ollama model
* Weather and news features depend on external services

## What I Learned

Building Atlas gave me hands-on experience with several parts of practical software development:

* Python application structure
* Working with external APIs
* Integrating a local LLM
* JSON-based data storage
* Designing a simple memory system
* Debugging and handling errors
* Managing a project with Git and GitHub
* Working with AI-assisted development as part of the development process

## AI-Assisted Development

AI tools were used throughout the development of Atlas as a development and problem-solving assistant.

They were used for exploring implementation approaches, debugging, explaining technical concepts, improving code, and troubleshooting errors.

The project direction, feature decisions, testing, and final implementation choices were made by the author.

## Future Improvements

Possible future improvements include:

* A graphical or web interface
* More advanced conversational memory
* Better natural-language command recognition
* Improved error handling
* Conversation history management
* Support for more capable local language models
* A more modular architecture

## Development

Atlas is an evolving personal project. Each feature was added as part of the process of learning how different components of a Python application can work together.

The project is intentionally kept relatively simple so that its architecture and development process remain understandable and easy to extend.

---

**Author:** Sanam
**Project:** Atlas — Personal AI Assistant
