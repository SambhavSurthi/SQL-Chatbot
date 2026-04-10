# SQL Chatbot

This project is organized as a modular, production-style Streamlit application.

## Run

```bash
streamlit run main.py
```

## Project Structure

```text
app/
  config/
    constants.py        # Providers, UI option values, default model names
  core/
    state.py            # Streamlit session state helpers
  db/
    connection.py       # DB URI and uploaded SQLite connection utilities
  llm/
    factory.py          # LLM provider/model factory
  services/
    query_service.py    # Application service orchestrating query flow
  sql/
    generator.py        # Prompt + SQL generation/parsing
    safety.py           # Read-only and dialect safety checks
    executor.py         # SQL execution + human-friendly result formatting
  ui/
    app.py              # Streamlit app composition and page setup
    sidebar.py          # Sidebar controls and DB connect actions
    chat.py             # Chat rendering and user question handling
main.py                 # Minimal entrypoint
```

## Flow

1. User configures model and DB in the sidebar.
2. User asks a natural-language question.
3. SQL is generated with schema + dialect context.
4. Query is validated for safety.
5. Query executes and renders as readable summary + table.
