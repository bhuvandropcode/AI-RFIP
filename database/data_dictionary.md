
# ARFIP – Financial Banking Data Dictionary

## Project Information

- Project: AI-Powered Risk & Fraud Intelligence Platform
- Primary Banking Domain: JPMorgan Chase-inspired
- Data Classification: Synthetic / Simulated
- Initial Transaction Target: 100,000

## 1. Customer Domain

1. Customers
2. Customer Addresses
3. Devices

## 2. Account Domain

4. Accounts
5. Cards
6. Account Balances
7. Branches

## 3. Transaction Domain

8. Transactions
9. Payments
10. Transfers
11. Merchants

## 4. Risk and Monitoring Domain

12. Fraud Alerts

## Data Modeling Principles

- Every entity must have a clearly defined primary key.
- Relationships must use appropriate foreign keys.
- Customer and account identifiers must be unique.
- Transaction amounts must use appropriate decimal precision.
- Dates and timestamps must use consistent formats.
- All generated customer and financial records must be fictional.
- Data quality and validation rules must be documented.



---

# 2. Customers Table

## Table Name: customers

**Purpose:** Stores fictional customer profile information for the ARFIP banking platform.

**Primary Key:** customer_id

| Column | PostgreSQL Data Type | Required | Description |
|---|---|---|---|
| customer_id | VARCHAR(20) | Yes | Unique customer identifier |
| first_name | VARCHAR(100) | Yes | Customer first name |
| last_name | VARCHAR(100) | Yes | Customer last name |
| date_of_birth | DATE | Yes | Customer date of birth |
| email | VARCHAR(254) | No | Customer email address |
| phone_number | VARCHAR(20) | No | Customer contact number |
| address_line | VARCHAR(200) | No | Residential address |
| city | VARCHAR(100) | No | Customer city |
| state | CHAR(2) | No | State abbreviation |
| postal_code | VARCHAR(10) | No | Postal or ZIP code |
| country | CHAR(2) | Yes | ISO country code |
| customer_since | DATE | Yes | Date customer relationship began |
| customer_status | VARCHAR(20) | Yes | Active, Inactive or Closed |
| customer_segment | VARCHAR(20) | Yes | Retail, Premium or Business |
| occupation | VARCHAR(100) | No | Customer occupation |
| annual_income_range | VARCHAR(30) | No | Simulated annual income band |
| risk_category | VARCHAR(10) | Yes | Low, Medium or High |
| preferred_channel | VARCHAR(20) | Yes | Mobile, Online or Branch |
| created_at | TIMESTAMPTZ | Yes | Record creation timestamp |
| updated_at | TIMESTAMPTZ | Yes | Last update timestamp |

## Customer Data Quality Rules

1. customer_id must be unique and non-null.
2. first_name and last_name must not be empty.
3. date_of_birth must represent an adult customer.
4. email must follow a valid email format when provided.
5. country must use a valid ISO country code.
6. customer_since cannot be a future date.
7. customer_status must be Active, Inactive or Closed.
8. customer_segment must be Retail, Premium or Business.
9. risk_category must be Low, Medium or High.
10. preferred_channel must be Mobile, Online or Branch.
11. updated_at cannot precede created_at.


