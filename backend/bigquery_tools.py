# graduate_project/backend/bigquery_tools.py

from google.cloud import bigquery
from google.api_core.exceptions import GoogleAPICallError
from backend.config import PROJECT_ID, BQ_DATASET

# Initialize BigQuery client
# We do not set the default_dataset on the client globally to allow flexibility,
# but we will enforce it in the query function.
client = bigquery.Client(project=PROJECT_ID)


def list_tables() -> list[str]:
    """
    List all tables in the configured BigQuery dataset.
    Returns a list of table IDs (names).
    """
    dataset_ref = f"{PROJECT_ID}.{BQ_DATASET}"
    try:
        tables = client.list_tables(dataset_ref)
        return [table.table_id for table in tables]
    except GoogleAPICallError as e:
        print(f"Error listing tables: {e}")
        return []


def describe_table(table_name: str) -> list[dict]:
    """
    Return schema details for a given table.
    """
    # Sanitize input slightly to prevent obvious path traversal, though BQ handles this well.
    safe_table_name = table_name.strip()
    
    table_ref = f"{PROJECT_ID}.{BQ_DATASET}.{safe_table_name}"
    
    try:
        table = client.get_table(table_ref)
        return [
            {
                "name": field.name,
                "type": field.field_type,
                "mode": field.mode,
                "description": field.description or ""
            }
            for field in table.schema
        ]
    except Exception as e:
        return [{"error": f"Could not fetch schema for table '{table_name}': {str(e)}"}]


def execute_sql_query(sql: str) -> list[dict] | dict:
    """
    Execute a SELECT-only SQL query against BigQuery.
    """
    if not sql or not sql.strip():
        return {"error": "SQL query cannot be empty"}

    normalized_sql = sql.strip().lower()

    # Basic safety check
    if not normalized_sql.startswith(("select", "with")):
        return {"error": "Only SELECT or WITH statements are allowed"}

    # Set the default dataset so the LLM can write "FROM table"
    job_config = bigquery.QueryJobConfig(
        default_dataset=f"{PROJECT_ID}.{BQ_DATASET}",
        maximum_bytes_billed=100000000  # Cap at 100MB per query for cost safety
    )

    try:
        query_job = client.query(sql, job_config=job_config)
        results = query_job.result()  # Waits for query to complete
        
        # Convert RowIterator to list of dicts
        return [dict(row) for row in results]
        
    except GoogleAPICallError as e:
        # Return the error message to the LLM so it can try to fix the SQL
        return {"error": f"SQL Execution Failed: {e.message}"}
    except Exception as e:
        return {"error": f"Unexpected error: {str(e)}"}