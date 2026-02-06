# graduate_project/backend/tool_definitions.py

from vertexai.generative_models import FunctionDeclaration, Tool

list_tables_tool = FunctionDeclaration(
    name="list_tables",
    description="List all tables in the BigQuery dataset",
    parameters={"type": "object", "properties": {}},
)

describe_table_tool = FunctionDeclaration(
    name="describe_table",
    description="Get schema of a specific table",
    parameters={
        "type": "object",
        "properties": {
            "table_name": {"type": "string"},
        },
        "required": ["table_name"],
    },
)

execute_sql_query_tool = FunctionDeclaration(
    name="execute_sql_query",
    description="Execute a SELECT SQL query against BigQuery",
    parameters={
        "type": "object",
        "properties": {
            "sql": {"type": "string"},
        },
        "required": ["sql"],
    },
)

bigquery_tool = Tool(
    function_declarations=[
        list_tables_tool,
        describe_table_tool,
        execute_sql_query_tool,
    ]
)