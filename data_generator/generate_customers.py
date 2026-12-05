import random
from datetime import date, datetime, timedelta, timezone
from calendar import monthrange
import re

# Customer identity data
FIRST_NAMES = [
    "James", "Michael", "Robert", "John", "David",
    "Mary", "Patricia", "Jennifer", "Linda", "Elizabeth",
    "William", "Richard", "Joseph", "Thomas", "Daniel",
    "Barbara", "Susan", "Jessica", "Sarah", "Karen"
]

LAST_NAMES = [
    "Smith", "Johnson", "Williams", "Brown", "Jones",
    "Garcia", "Miller", "Davis", "Rodriguez", "Wilson",
    "Anderson", "Thomas", "Taylor", "Moore", "Jackson"
]

# Customer classification
CUSTOMER_STATUSES = ["Active", "Inactive", "Closed"]

CUSTOMER_SEGMENTS = ["Retail", "Premium", "Business"]

RISK_CATEGORIES = ["Low", "Medium", "High"]

PREFERRED_CHANNELS = ["Mobile", "Online", "Branch"]

# Synthetic customer locations (United States)


LOCATIONS = [
    {
        "city": "Chicago",
        "state": "IL",
        "postal_code": "60601",
        "country": "US",
        "area_codes": ["312", "773", "872"]
    },
    {
        "city": "New York",
        "state": "NY",
        "postal_code": "10001",
        "country": "US",
        "area_codes": ["212", "332", "646", "917"]
    },
    {
        "city": "Seattle",
        "state": "WA",
        "postal_code": "98101",
        "country": "US",
        "area_codes": ["206", "564"]
    },
    {
        "city": "Austin",
        "state": "TX",
        "postal_code": "73301",
        "country": "US",
        "area_codes": ["512", "737"]
    },
    {
        "city": "San Francisco",
        "state": "CA",
        "postal_code": "94102",
        "country": "US",
        "area_codes": ["415", "628"]
    },
    {
        "city": "Boston",
        "state": "MA",
        "postal_code": "02108",
        "country": "US",
        "area_codes": ["617", "857"]
    },
    {
        "city": "Denver",
        "state": "CO",
        "postal_code": "80202",
        "country": "US",
        "area_codes": ["303", "720"]
    },
    {
        "city": "Atlanta",
        "state": "GA",
        "postal_code": "30303",
        "country": "US",
        "area_codes": ["404", "470", "678", "770"]
    }
]

# Synthetic street address components

STREET_NAMES = [
    "Oak Street",
    "Maple Avenue",
    "Lake Street",
    "Washington Boulevard",
    "Lincoln Avenue",
    "Park Road",
    "Cedar Lane",
    "Madison Street",
    "River Road",
    "Highland Avenue"
]

# Synthetic customer occupation categories

OCCUPATIONS = [
    "Software Engineer",
    "Data Analyst",
    "Teacher",
    "Doctor",
    "Nurse",
    "Accountant",
    "Business Owner",
    "Financial Analyst",
    "Marketing Manager",
    "Sales Representative",
    "Consultant",
    "Student",
    "Retired",
    "Operations Manager",
    "Project Manager"
]

# Synthetic annual income ranges

ANNUAL_INCOME_RANGES = [
    "Below 25000",
    "25000-49999",
    "50000-74999",
    "75000-99999",
    "100000-149999",
    "150000-199999",
    "200000+"
]

def generate_customer_id(sequence_number):
    """
    Generate a unique customer ID.

    Example:
    sequence_number = 1
    Returns: CUST000000000001
    """
    return f"CUST{sequence_number:012d}"

def generate_street_address():
    """
    Generate a fictional street address.

    Example:
    1847 Oak Street
    """
    street_number = random.randint(100, 9999)
    street_name = random.choice(STREET_NAMES)

    return f"{street_number} {street_name}"

def generate_date_of_birth():
    """
    Generate a fictional date of birth
    for a customer aged between 18 and 85.
    """
    today = date.today()

    earliest_date = add_years(today, -85)
    latest_date = add_years(today, -18)

    days_between = (latest_date - earliest_date).days
    random_days = random.randint(0, days_between)

    return earliest_date + timedelta(days=random_days)

def add_years(original_date, years):
    """
    Add years to a date while handling leap years.
    """
    target_year = original_date.year + years

    last_day_of_month = monthrange(
        target_year,
        original_date.month
    )[1]

    target_day = min(
        original_date.day,
        last_day_of_month
    )

    return original_date.replace(
        year=target_year,
        day=target_day
    )

def generate_customer_since(date_of_birth):
    """
    Generate a registration date when the customer
    is at least 18 years old.
    """
    today = date.today()

    eighteenth_birthday = add_years(date_of_birth, 18)

    earliest_date = max(
        date(2000, 1, 1),
        eighteenth_birthday
    )

    days_between = (today - earliest_date).days
    random_days = random.randint(0, days_between)

    return earliest_date + timedelta(days=random_days)


def generate_email(first_name, last_name, sequence_number):
    """
    Generate a fictional customer email address.
    """
    return (
        f"{first_name.lower()}."
        f"{last_name.lower()}"
        f"{sequence_number}@example.com"
    )

def generate_phone_number(location):
    """
    Generate a fictional US phone number
    using the selected location's area code.
    """
    area_code = random.choice(location["area_codes"])

    subscriber_number = random.randint(100, 199)

    return f"+1-{area_code}-555-{subscriber_number:04d}"

def generate_customer_name():
    """
    Generate a fictional customer first and last name.
    """
    first_name = random.choice(FIRST_NAMES)
    last_name = random.choice(LAST_NAMES)

    return first_name, last_name



# Customer data generation configuration
TOTAL_CUSTOMERS = 1_000

# Batch processing configuration
BATCH_SIZE = 10_000

# Reproducible synthetic data generation
RANDOM_SEED = 42

random.seed(RANDOM_SEED)

# Synthetic customer attribute distributions

CUSTOMER_STATUS_WEIGHTS = [0.90, 0.07, 0.03]

CUSTOMER_SEGMENT_WEIGHTS = [0.75, 0.20, 0.05]

RISK_CATEGORY_WEIGHTS = [0.70, 0.25, 0.05]

PREFERRED_CHANNEL_WEIGHTS = [0.55, 0.35, 0.10]

# Temporary phone number test code

# chicago_location = LOCATIONS[0]

#for _ in range(5):
# print(generate_phone_number(chicago_location))

def generate_customer_location():
    """
    Select a synthetic customer location.
    """
    return random.choice(LOCATIONS)

def generate_customer_segment():
    """
    Generate a customer segment using weighted probabilities.
    """
    return random.choices(
        CUSTOMER_SEGMENTS,
        weights=CUSTOMER_SEGMENT_WEIGHTS,
        k=1
    )[0]

def generate_customer_status():
    """
    Generate customer status using weighted probabilities.
    """
    return random.choices(
        CUSTOMER_STATUSES,
        weights=CUSTOMER_STATUS_WEIGHTS,
        k=1
    )[0]

def generate_risk_category():
    """
    Generate a synthetic customer risk category.
    """
    return random.choices(
        RISK_CATEGORIES,
        weights=RISK_CATEGORY_WEIGHTS,
        k=1
    )[0]

def generate_preferred_channel():
    """
    Generate a preferred banking channel using weighted probabilities.
    """
    return random.choices(
        PREFERRED_CHANNELS,
        weights=PREFERRED_CHANNEL_WEIGHTS,
        k=1
    )[0]

def generate_employment_details():
    """
    Generate synthetic occupation and annual income range.
    """
    occupation = random.choice(OCCUPATIONS)
    annual_income_range = random.choice(ANNUAL_INCOME_RANGES)

    return occupation, annual_income_range


def generate_customer(sequence_number):

    """
    Generate one complete synthetic banking customer record.
    """

    # 1. Generate customer identity
    customer_id = generate_customer_id(sequence_number)

    first_name, last_name = generate_customer_name()

    # 2. Select customer location
    location = generate_customer_location()

    # 3. Generate address
    address_line = generate_street_address()

    city = location["city"]
    state = location["state"]
    postal_code = location["postal_code"]
    country = location["country"]

    # 4. Generate contact information
    email = generate_email(
        first_name,
        last_name,
        sequence_number
    )

    phone_number = generate_phone_number(location)

    # 5. Generate customer dates
    date_of_birth = generate_date_of_birth()

    customer_since = generate_customer_since(date_of_birth)

    # 6. Generate customer classifications
    customer_status = generate_customer_status()

    customer_segment = generate_customer_segment()

    risk_category = generate_risk_category()

    preferred_channel = generate_preferred_channel()

    # 7. Generate employment details
    occupation, annual_income_range = generate_employment_details()

    # 8. Generate record timestamps
    created_at = datetime.now(timezone.utc)
    updated_at = created_at

    # 9. Return the complete customer record
    return {
        "customer_id": customer_id,
        "first_name": first_name,
        "last_name": last_name,
        "date_of_birth": date_of_birth,
        "email": email,
        "phone_number": phone_number,
        "address_line": address_line,
        "city": city,
        "state": state,
        "postal_code": postal_code,
        "country": country,
        "customer_since": customer_since,
        "customer_status": customer_status,
        "customer_segment": customer_segment,
        "occupation": occupation,
        "annual_income_range": annual_income_range,
        "risk_category": risk_category,
        "preferred_channel": preferred_channel,
        "created_at": created_at,
        "updated_at": updated_at,
    }

def generate_customers(total_customers):
    """
    Generate multiple synthetic customer records.

    Args:
        total_customers: Number of customer records to generate.

    Returns:
        A list containing generated customer records.
    """

    customers = []

    for sequence_number in range(1, total_customers + 1):

        customer = generate_customer(sequence_number)

        customers.append(customer)

    return customers


def validate_customer(customer):
    """
    Validate completeness, dates, classifications,
    identifiers, contact information and timestamps.
    """

    errors = []

    required_fields = [
        "customer_id",
        "first_name",
        "last_name",
        "date_of_birth",
        "country",
        "customer_since",
        "customer_status",
        "customer_segment",
        "risk_category",
        "preferred_channel",
        "created_at",
        "updated_at"
    ]

    # 1. Validate required fields
    for field in required_fields:
        value = customer.get(field)

        if value is None or (
            isinstance(value, str) and value.strip() == ""
        ):
            errors.append(f"Missing required field: {field}")

    # 2. Validate customer ID format
    customer_id = customer.get("customer_id")

    if customer_id is not None:
        if not isinstance(customer_id, str) or not re.fullmatch(
            r"CUST\d{12}", customer_id
        ):
            errors.append("Invalid customer ID format.")

    # 3. Validate date of birth
    date_of_birth = customer.get("date_of_birth")
    valid_dob = (
        isinstance(date_of_birth, date)
        and not isinstance(date_of_birth, datetime)
    )

    if date_of_birth is not None and not valid_dob:
        errors.append("Date of birth must be a valid date.")

    if valid_dob:
        today = date.today()
        minimum_birth_date = add_years(today, -18)

        if date_of_birth > today:
            errors.append("Date of birth cannot be in the future.")

        elif date_of_birth > minimum_birth_date:
            errors.append("Customer must be at least 18 years old.")

    # 4. Validate customer registration date
    customer_since = customer.get("customer_since")

    valid_registration_date = (
        isinstance(customer_since, date)
        and not isinstance(customer_since, datetime)
    )

    if customer_since is not None and not valid_registration_date:
        errors.append("Customer registration date must be a valid date.")

    if valid_registration_date:
        if customer_since > date.today():
            errors.append("Customer registration date cannot be in the future.")

        if valid_dob and customer_since < add_years(date_of_birth, 18):
            errors.append(
                "Customer registration cannot be before the 18th birthday."
            )

    # 5. Validate customer status
    customer_status = customer.get("customer_status")

    if customer_status is not None:
        if customer_status not in CUSTOMER_STATUSES:
            errors.append(f"Invalid customer status: {customer_status}")

    # 6. Validate customer segment
    customer_segment = customer.get("customer_segment")

    if customer_segment is not None:
        if customer_segment not in CUSTOMER_SEGMENTS:
            errors.append(f"Invalid customer segment: {customer_segment}")

    # 7. Validate risk category
    risk_category = customer.get("risk_category")

    if risk_category is not None:
        if risk_category not in RISK_CATEGORIES:
            errors.append(
                f"Invalid customer risk category: {risk_category}"
            )

    # 8. Validate preferred banking channel
    preferred_channel = customer.get("preferred_channel")

    if preferred_channel is not None:
        if preferred_channel not in PREFERRED_CHANNELS:
            errors.append(
                f"Invalid preferred channel: {preferred_channel}"
            )

    # 9. Validate email format
    email = customer.get("email")

    if email is not None and email != "":
        if not isinstance(email, str) or not re.fullmatch(
            r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
            email
        ):
            errors.append("Invalid email address format.")

    # 10. Validate phone number format
    phone_number = customer.get("phone_number")

    if phone_number is not None and phone_number != "":
        if not isinstance(phone_number, str) or not re.fullmatch(
            r"\+1-\d{3}-555-01\d{2}",
            phone_number
        ):
            errors.append("Invalid fictional US phone number format.")

    # 11. Validate timestamps
    created_at = customer.get("created_at")
    updated_at = customer.get("updated_at")

    valid_created_at = isinstance(created_at, datetime)
    valid_updated_at = isinstance(updated_at, datetime)

    if created_at is not None and not valid_created_at:
        errors.append("Created timestamp must be a datetime.")

    if updated_at is not None and not valid_updated_at:
        errors.append("Updated timestamp must be a datetime.")

    if valid_created_at and valid_updated_at:

        created_aware = (
            created_at.tzinfo is not None
            and created_at.utcoffset() is not None
        )

        updated_aware = (
            updated_at.tzinfo is not None
            and updated_at.utcoffset() is not None
        )

        if not created_aware:
            errors.append("Created timestamp must be timezone-aware.")

        if not updated_aware:
            errors.append("Updated timestamp must be timezone-aware.")

        if created_aware and updated_aware:
            if updated_at < created_at:
                errors.append(
                    "Updated timestamp cannot be before created timestamp."
                )

    return errors



if __name__ == "__main__":

    # Generate one valid customer
    sample_customer = generate_customer(1)

    # Test the original customer
    validation_errors = validate_customer(sample_customer)

    print("\nVALID CUSTOMER TEST:")

    if validation_errors:
        print("FAILED")

        for error in validation_errors:
            print(error)
    else:
        print("PASSED: Valid customer accepted.")

    # Test all remaining validation rules
    validation_cases = [
        (
            "Invalid customer ID",
            "customer_id",
            "CUSTOMER123"
        ),
        (
            "Invalid registration date",
            "customer_since",
            date(1960, 1, 1)
        ),
        (
            "Invalid preferred channel",
            "preferred_channel",
            "ATM"
        ),
        (
            "Invalid email",
            "email",
            "invalid-email"
        ),
        (
            "Invalid phone number",
            "phone_number",
            "+1-415-123-4567"
        ),
        (
            "Invalid timestamp order",
            "updated_at",
            sample_customer["created_at"] - timedelta(days=1)
        )
    ]

    print("\nADDITIONAL NEGATIVE TESTS:")

    for test_name, field, invalid_value in validation_cases:

        test_customer = sample_customer.copy()

        test_customer[field] = invalid_value

        test_errors = validate_customer(test_customer)

        if test_errors:
            print(f"PASSED: {test_name} correctly rejected.")

            for error in test_errors:
                print(f"  - {error}")

        else:
            print(f"FAILED: {test_name} was not detected.")

    # Final customer field count
    print("\nCUSTOMER RECORD SUMMARY:")
    print(f"Total fields: {len(sample_customer)}")
    print(f"Customer ID: {sample_customer['customer_id']}")


    # Generate the complete synthetic customer dataset
    all_customers = generate_customers(TOTAL_CUSTOMERS)

    # Validate every generated customer
    valid_count = 0
    invalid_count = 0

    for customer in all_customers:

        errors = validate_customer(customer)

        if errors:
            invalid_count += 1
        else:
            valid_count += 1

    # Display batch validation results
    print("\nBATCH VALIDATION SUMMARY:")
    print(f"Total customers generated: {len(all_customers)}")
    print(f"Valid customers: {valid_count}")
    print(f"Invalid customers: {invalid_count}")

        # Check customer ID uniqueness
    customer_ids = [
        customer["customer_id"]
        for customer in all_customers
    ]

    unique_customer_ids = set(customer_ids)

    print("\nCUSTOMER ID UNIQUENESS CHECK:")
    print(f"Total customer IDs: {len(customer_ids)}")
    print(f"Unique customer IDs: {len(unique_customer_ids)}")
    print(
        f"Duplicate customer IDs: "
        f"{len(customer_ids) - len(unique_customer_ids)}"
    )