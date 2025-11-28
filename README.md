# Currency Converter using LLM

This project is a currency converter application that leverages a Large Language Model (LLM) to process natural language requests for currency conversion. It uses `Ollama` to run the LLM locally and an external API for fetching real-time exchange rates. Also ensure you use langraph as langchain no longer supports. This is just for studies.

## Features

-   **Natural Language Interface**: Ask for conversions in plain English (e.g., "Convert 20 USD to INR").
-   **Real-time Rates**: Fetches live currency exchange rates.
-   **Local LLM**: Uses `llama3.2:3b` via Ollama for processing.
-   **Tool Calling**: Demonstrates the use of LLM tool calling capabilities with LangChain.

## Prerequisites

-   **Python 3.12+**
-   **Ollama**: You need to have [Ollama](https://ollama.com/) installed and running.
-   **Llama 3.2 Model**: Pull the required model using Ollama:
    ```bash
    ollama pull llama3.2:3b
    ```

## Installation

1.  **Clone the repository** (if applicable) or navigate to the project directory.

2.  **Create a virtual environment** (recommended):
    ```bash
    python -m venv venv
    # Windows
    venv\Scripts\activate
    # macOS/Linux
    source venv/bin/activate
    ```

3.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

## Configuration

1.  Create a `.env` file in the root directory.
2.  Add your Exchange Rate API URL to the `.env` file:
    ```env
    EXCHANGE_API_URL=https://api.exchangerate-api.com/v4/latest
    ```
    *(Note: The code expects the URL to be usable as `{API_URL}/{base_currency}`. Adjust if you are using a different API provider that requires an API key or different structure.)*

## Usage

Run the main converter script:

```bash
python converter.py
```

The script is currently set up to run a predefined query: *"What is the conversion factor between USD and INR, and based on that convert 20 USD to INR?"*

You can modify the `messages` list in `converter.py` to ask different questions.

## Project Structure

-   `converter.py`: Main script containing the LLM logic, tools, and execution flow.
-   `requirements.txt`: List of Python dependencies.
-   `.env`: Configuration file for environment variables.
