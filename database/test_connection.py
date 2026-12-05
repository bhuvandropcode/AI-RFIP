import os
import psycopg
from dotenv import load_dotenv

# Load database credentials from the project .env file
load_dotenv()

# Connect to PostgreSQL
try:
    with psycopg.connect(
        host="localhost",
        port=os.getenv("POSTGRES_PORT"),
        dbname=os.getenv("POSTGRES_DB"),
        user=os.getenv("POSTGRES_USER"),
        password=os.getenv("POSTGRES_PASSWORD")
    ) as connection:

        print("Successfully connected to PostgreSQL!")

        with connection.cursor() as cursor:
            cursor.execute("SELECT version();")
            database_version = cursor.fetchone()

            print("PostgreSQL version:")
            print(database_version[0])

except Exception as error:
    print("Database connection failed:")
    print(error)