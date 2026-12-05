
-- ARFIP: Create Customers Table
-- Banking domain: JPMorgan Chase-inspired
-- Data classification: Synthetic / Simulated

CREATE TABLE customers (
    customer_id VARCHAR(20) PRIMARY KEY,
    first_name VARCHAR(100) NOT NULL,
    last_name VARCHAR(100) NOT NULL,
    date_of_birth DATE NOT NULL,
    email VARCHAR(254),
    phone_number VARCHAR(20),
    address_line VARCHAR(200),
    city VARCHAR(100),
    state CHAR(2),
    postal_code VARCHAR(10),
    country CHAR(2) NOT NULL,
    customer_since DATE NOT NULL,

    customer_status VARCHAR(20) NOT NULL
        CHECK (customer_status IN ('Active', 'Inactive', 'Closed')),

    customer_segment VARCHAR(20) NOT NULL
        CHECK (customer_segment IN ('Retail', 'Premium', 'Business')),

    occupation VARCHAR(100),
    annual_income_range VARCHAR(30),

    risk_category VARCHAR(10) NOT NULL
        CHECK (risk_category IN ('Low', 'Medium', 'High')),

    preferred_channel VARCHAR(20) NOT NULL
        CHECK (preferred_channel IN ('Mobile', 'Online', 'Branch')),

    created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT chk_customer_timestamps
        CHECK (updated_at >= created_at)
);
