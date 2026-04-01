import os

from dotenv import load_dotenv

#this file is just making a string that can be
# used when we connect to db.

# Load the .env file from the project root into the environment.
# After this line, os.getenv() can read values like DB_HOST, DB_PORT, etc.
# If .env does not exist, this does nothing (no crash).
load_dotenv()


def get_connection_string() -> str:
    """Read database settings from environment variables and return a psycopg2 DSN string.

    Raises ValueError if any required variable is missing from the environment.
    """

    # The names of all variables this function needs.
    # If any of these are missing from .env, we raise an error immediately
    # so the problem is obvious rather than causing a confusing crash later.
    required = ["DB_HOST", "DB_PORT", "DB_NAME", "DB_USER", "DB_PASSWORD"]

    # Read each variable from the environment.
    # os.getenv() returns None if the variable is not set.
    values = {key: os.getenv(key) for key in required}

    # Check for any missing variables and raise a clear error if found.
    missing = [key for key, val in values.items() if not val]
    if missing:
        raise ValueError(
            f"Missing required environment variable(s): {', '.join(missing)}. "
            "Check your .env file."
        )

    # Build the DSN (Data Source Name) string.
    # This is the format psycopg2 uses to connect to PostgreSQL.
    # Example result: "host=localhost port=5432 dbname=newsdb user=postgres password=postgres"
    connection_string = (
        f"host={values['DB_HOST']} "
        f"port={values['DB_PORT']} "
        f"dbname={values['DB_NAME']} "
        f"user={values['DB_USER']} "
        f"password={values['DB_PASSWORD']}"
    )

    return connection_string


if __name__ == "__main__":
    # Quick manual test: run this file directly to confirm it works.
    # Usage: python3 app/config.py
    conn_str = get_connection_string()
    print("Connection string loaded successfully:")
    print(conn_str)
