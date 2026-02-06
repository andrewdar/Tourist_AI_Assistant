# Tourist Attractions AI Assistant 🌍

## Project Overview
This project is an intelligent conversational agent designed to assist tourists with information about attractions, cities, and ticket prices. It utilizes **Google Vertex AI (Gemini 2.5 Flash)** for natural language understanding and **Google BigQuery** for accurate, real-time data retrieval.

## Key Features (Requirements)
*   **Contextual Awareness:** The bot is primed with a System Message containing the database schema, ensuring it understands domain constraints (e.g., "Currency is EUR").
*   **Function Calling:** The solution utilizes native LLM Function Calling. It does not parse SQL from free-text; instead, the model invokes specific tools (`execute_sql_query`, `list_tables`) which the backend executes safely.
*   **No Hardcoded Logic:** The conversation flow is dynamic. The LLM decides when to query the database and when to answer directly.
*   **Data-Driven:** All answers regarding prices, ratings, and locations are fetched from a BigQuery dataset.

## Architecture
1.  **Frontend:** Streamlit (Python)
2.  **LLM Orchestrator:** Vertex AI SDK (Python)
3.  **Database:** Google BigQuery
4.  **Pattern:** ReAct / Tool-Use Loop

## Project Structure
```text
graduate_project/
├── backend/
│   ├── chatbot.py          # Core Logic: Function Calling Loop & State Management
│   ├── tool_definitions.py # Vertex AI Tool Schemas
│   ├── bigquery_tools.py   # Database Interface
│   ├── config.py           # Environment & Path Management
|   |—— vertex_client.py    # Vertex AI SDK
│   └── system_prompt.txt   # System Instructions & Schema Definition
├── streamlit_app/
│   └── app.py              # Frontend UI
├── tests/
│   └── test_backend.py     # Validation Script
└── requirements.txt