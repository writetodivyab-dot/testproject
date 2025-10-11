#!/usr/bin/env python3
"""
Simulates various types of build failures for demonstration purposes.
This script intentionally fails to trigger the AI analysis pipeline.
"""

import sys
import random

def simulate_database_error():
    """Simulate a database connection failure"""
    print("=" * 60)
    print("RUNNING DATABASE TESTS")
    print("=" * 60)
    print("Connecting to database at localhost:5432...")
    print("Database: test_db")
    print("User: jenkins_user")
    print()
    raise ConnectionError(
        "psycopg2.OperationalError: could not connect to server: "
        "Connection refused. Is the server running on host 'localhost' "
        "and accepting TCP/IP connections on port 5432?"
    )

def simulate_import_error():
    """Simulate a missing dependency"""
    print("=" * 60)
    print("RUNNING IMPORT TESTS")
    print("=" * 60)
    print("Loading application modules...")
    print()
    raise ImportError(
        "ModuleNotFoundError: No module named 'pandas'. "
        "This package is required for data processing. "
        "Install it with: pip install pandas"
    )

def simulate_assertion_error():
    """Simulate a test assertion failure"""
    print("=" * 60)
    print("RUNNING UNIT TESTS")
    print("=" * 60)
    print("Test: test_user_authentication...")
    print("Expected: User login successful")
    print("Actual: Authentication failed")
    print()
    raise AssertionError(
        "Expected status code 200 but got 401. "
        "User authentication failed: Invalid credentials provided. "
        "Check username and password configuration."
    )

def simulate_file_not_found():
    """Simulate a missing configuration file"""
    print("=" * 60)
    print("LOADING CONFIGURATION")
    print("=" * 60)
    print("Reading config from: /etc/app/config.yaml")
    print()
    raise FileNotFoundError(
        "Configuration file not found: /etc/app/config.yaml. "
        "Ensure the configuration file exists and has proper read permissions."
    )

def simulate_timeout_error():
    """Simulate a network timeout"""
    print("=" * 60)
    print("RUNNING API INTEGRATION TESTS")
    print("=" * 60)
    print("Calling external API: https://api.example.com/v1/data")
    print("Waiting for response...")
    print()
    raise TimeoutError(
        "Request to https://api.example.com/v1/data timed out after 30 seconds. "
        "The external service may be down or experiencing high latency."
    )

def main():
    """Main function to randomly select and trigger a failure"""
    failures = [
        simulate_database_error,
        simulate_import_error,
        simulate_assertion_error,
        simulate_file_not_found,
        simulate_timeout_error
    ]
    
    # Randomly select a failure type for variety in demos
    selected_failure = random.choice(failures)
    
    print("\n" + "=" * 60)
    print("BUILD EXECUTION STARTED")
    print("=" * 60)
    print(f"Failure type: {selected_failure.__name__}")
    print()
    
    try:
        selected_failure()
    except Exception as e:
        print()
        print("=" * 60)
        print("BUILD FAILED")
        print("=" * 60)
        print(f"Error Type: {type(e).__name__}")
        print(f"Error Message: {str(e)}")
        print("=" * 60)
        sys.exit(1)

if __name__ == "__main__":
    main()