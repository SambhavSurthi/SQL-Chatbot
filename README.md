# Data Chatbot

A modular Streamlit app that lets users chat with their data sources using natural language.
It supports both general assistant questions and source-aware data queries with readable output.

## Features

- Natural-language questions to data sources
- Provider selection for `Google Gemini`, `Groq`, and `Hugging Face`
- Separate model dropdowns for general chat and data querying
- Supported sources:
  - SQLite
  - PostgreSQL
  - MySQL
  - CSV upload
  - MongoDB (experimental NoSQL support)
- Readable query output as summary text plus table view
- Multi-session chat history with resume, create, and delete support
- Context-aware follow-up questions
- SQL safety checks for read-only execution

## Demo Flow of application

1. Choose your provider and models from the sidebar.
2. Connect a database, CSV, or MongoDB collection.
3. Start a new chat or resume a previous conversation.
4. Ask a question in plain English.
5. The app decides whether the question is a general chat request or a data query.
6. The response is shown with readable text and a table when relevant.

## Requirements

- Python 3.14+
- A valid API key for the selected provider
- Optional database credentials if you are using PostgreSQL or MySQL
- Optional MongoDB connection details if you are using the NoSQL mode

## Installation

Install dependencies:

```bash
pip install -r requirements.txt
```

If you use `uv`:

```bash
uv sync
```

## Run

```bash
streamlit run main.py
```

## Supported Connections

### SQL databases

- SQLite file upload
- SQLite via URI
- PostgreSQL via host, port, database, username, and password
- MySQL via host, port, database, username, and password

### File-based data

- CSV upload is loaded into a temporary SQLite-backed table so it can be queried naturally.

### NoSQL

- MongoDB collection support is available through a query-spec generation flow.
- This is experimental and best for simple find and aggregation style questions.

## Environment Variables

The app loads `.env` automatically with `python-dotenv`.

You can store provider keys there, for example:

```env
GOOGLE_API_KEY=your_google_api_key
GROQ_API_KEY=your_groq_api_key
HUGGINGFACEHUB_API_TOKEN=your_hf_token
```

## Project Structure

```text
main.py                     # Streamlit entrypoint
app/
  config/
    constants.py            # Providers, models, source names
  core/
    state.py                # Session state and chat persistence
  db/
    connection.py           # SQL, CSV, and MongoDB connection helpers
  llm/
    factory.py              # Model/provider factory
  nosql/
    generator.py            # MongoDB query generation
    executor.py             # MongoDB query execution
  services/
    context_service.py      # Context building from chat history
    general_service.py      # General assistant responses
    intent_service.py       # Routes question to general or data flow
    nosql_query_service.py   # MongoDB orchestration
    query_service.py        # SQL orchestration
  sql/
    generator.py            # SQL prompt and query extraction
    safety.py               # Read-only and dialect checks
    executor.py             # SQL execution and formatting
  ui/
    app.py                  # Page composition
    sidebar.py              # Sidebar controls and connections
    chat.py                 # Chat rendering and question handling
```

## How It Works

The app keeps two separate paths:

1. General chat path
   - Used for questions like “What is SQL?” or “Explain indexing”.
   - The selected general model answers directly.

2. Data query path
   - Used when the question is about a connected data source.
   - The selected data model generates SQL or Mongo query specs.
   - The app validates the request, executes it, and formats the results.

Chat history is persisted locally so previous conversations can be resumed from the sidebar.

## Notes

- Generated SQL is restricted to read-only queries.
- CSV uploads require a header row for best results.
- MongoDB support is intentionally lightweight and is best for common retrieval queries.
- Data-source selection and model selection are separated so you can use different models for general chat and data tasks.

## Troubleshooting

- If the app does not connect to your database, check the URI, credentials, and installed driver.
- If a CSV upload fails, confirm the file uses a consistent delimiter and has column headers.
- If the model returns invalid SQL, try rephrasing the question in simpler language.
- If previous chats do not appear, make sure the app can write to the local `data/` folder.

## License

No license has been specified for this project yet.
