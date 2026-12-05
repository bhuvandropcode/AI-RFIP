import os
from pathlib import Path

import psycopg
from dotenv import load_dotenv

from data_generator.generate_customers import (
    TOTAL_CUSTOMERS,
    generate_customers,
    validate_customer
)

# Identify the ARFIP project root directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Load database credentials from the project .env file
load_dotenv(PROJECT_ROOT / ".env")

# Read PostgreSQL connection settings from environment variables
DB_CONFIG = {
    "host": "localhost",
    "port": int(os.getenv("POSTGRES_PORT", "5432")),
    "dbname": os.getenv("POSTGRES_DB"),
    "user": os.getenv("POSTGRES_USER"),
    "password": os.getenv("POSTGRES_PASSWORD")
}

# Verify that all required database settings are available
def validate_database_config():

    required_settings = [
        "host",
        "port",
        "dbname",
        "user",
        "password"
    ]

    missing_settings = [
        setting
        for setting in required_settings
        if not DB_CONFIG.get(setting)
    ]

    if missing_settings:
        raise ValueError(
            f"Missing database configuration: {', '.join(missing_settings)}"
        )

    print("Database configuration verified.")

def prepare_customer_data():

    print("\nGenerating synthetic customer records...")

    customers = generate_customers(TOTAL_CUSTOMERS)

    print(f"Generated {len(customers)} customer records.")

    print("\nValidating customer records...")

    invalid_customers = []

    for customer in customers:

        errors = validate_customer(customer)

        if errors:
            invalid_customers.append({
                "customer_id": customer.get("customer_id"),
                "errors": errors
            })

    if invalid_customers:
        raise ValueError(
            f"Data validation failed for "
            f"{len(invalid_customers)} customer records."
        )

    print("All customer records passed validation.")

    return customers

def insert_customers(customers):

    if not customers:
        raise ValueError("No customer records available for insertion.")

    insert_query = """
        INSERT INTO customers (
            customer_id,
            first_name,
            last_name,
            date_of_birth,
            email,
            phone_number,
            address_line,
            city,
            state,
            postal_code,
            country,
            customer_since,
            customer_status,
            customer_segment,
            occupation,
            annual_income_range,
            risk_category,
            preferred_channel,
            created_at,
            updated_at
        )
        VALUES (
            %s, %s, %s, %s, %s,
            %s, %s, %s, %s, %s,
            %s, %s, %s, %s, %s,
            %s, %s, %s, %s, %s
        )
    """

    customer_records = [
        (
            customer["customer_id"],
            customer["first_name"],
            customer["last_name"],
            customer["date_of_birth"],
            customer["email"],
            customer["phone_number"],
            customer["address_line"],
            customer["city"],
            customer["state"],
            customer["postal_code"],
            customer["country"],
            customer["customer_since"],
            customer["customer_status"],
            customer["customer_segment"],
            customer["occupation"],
            customer["annual_income_range"],
            customer["risk_category"],
            customer["preferred_channel"],
            customer["created_at"],
            customer["updated_at"]
        )
        for customer in customers
    ]

    with psycopg.connect(**DB_CONFIG) as connection:

        with connection.cursor() as cursor:

            cursor.executemany(insert_query, customer_records)

    print(f"Successfully inserted {len(customer_records)} customers.")

if __name__ == "__main__":

    try:
        # Step 1: Validate database configuration
        validate_database_config()

        # Step 2: Generate and validate customer records
        customers = prepare_customer_data()

        # Step 3: Insert customers into PostgreSQL
        insert_customers(customers)

        print("\nCUSTOMER DATA LOAD COMPLETED SUCCESSFULLY.")

    except Exception as error:
        print("\nCUSTOMER DATA LOAD FAILED.")
        print(f"Error: {error}")