PROVIDER_GEMINI = "Google Gemini"
PROVIDER_GROQ = "Groq"
PROVIDER_HF = "Hugging Face"

MODEL_GEMINI_DEFAULT = "gemini-2.0-flash"
MODEL_GROQ_DEFAULT = "llama-3.3-70b-versatile"
MODEL_HF_DEFAULT = "mistralai/Mistral-7B-Instruct-v0.3"

DB_MODE_URI = "SQL Database URI"
DB_MODE_SQLITE = "Upload SQLite file"
DB_MODE_POSTGRES = "PostgreSQL"
DB_MODE_MYSQL = "MySQL"
DB_MODE_CSV = "Upload CSV"
DB_MODE_MONGODB = "MongoDB (NoSQL)"

DEFAULT_MODELS = {
    PROVIDER_GEMINI: MODEL_GEMINI_DEFAULT,
    PROVIDER_GROQ: MODEL_GROQ_DEFAULT,
    PROVIDER_HF: MODEL_HF_DEFAULT,
}

PROVIDER_MODEL_OPTIONS = {
    PROVIDER_GEMINI: [
        "gemini-2.0-flash",
        "gemini-2.5-flash",
        "gemini-2.5-pro",
    ],
    PROVIDER_GROQ: [
        "llama-3.3-70b-versatile",
        "llama-3.1-8b-instant",
        "mixtral-8x7b-32768",
    ],
    PROVIDER_HF: [
        "mistralai/Mistral-7B-Instruct-v0.3",
        "meta-llama/Llama-3.1-8B-Instruct",
        "Qwen/Qwen2.5-7B-Instruct",
    ],
}

SOURCE_DATA_MODELS = {
    PROVIDER_GEMINI: {
        DB_MODE_URI: MODEL_GEMINI_DEFAULT,
        DB_MODE_SQLITE: MODEL_GEMINI_DEFAULT,
        DB_MODE_POSTGRES: MODEL_GEMINI_DEFAULT,
        DB_MODE_MYSQL: MODEL_GEMINI_DEFAULT,
        DB_MODE_CSV: MODEL_GEMINI_DEFAULT,
        DB_MODE_MONGODB: MODEL_GEMINI_DEFAULT,
    },
    PROVIDER_GROQ: {
        DB_MODE_URI: MODEL_GROQ_DEFAULT,
        DB_MODE_SQLITE: MODEL_GROQ_DEFAULT,
        DB_MODE_POSTGRES: MODEL_GROQ_DEFAULT,
        DB_MODE_MYSQL: MODEL_GROQ_DEFAULT,
        DB_MODE_CSV: MODEL_GROQ_DEFAULT,
        DB_MODE_MONGODB: MODEL_GROQ_DEFAULT,
    },
    PROVIDER_HF: {
        DB_MODE_URI: MODEL_HF_DEFAULT,
        DB_MODE_SQLITE: MODEL_HF_DEFAULT,
        DB_MODE_POSTGRES: MODEL_HF_DEFAULT,
        DB_MODE_MYSQL: MODEL_HF_DEFAULT,
        DB_MODE_CSV: MODEL_HF_DEFAULT,
        DB_MODE_MONGODB: MODEL_HF_DEFAULT,
    },
}
