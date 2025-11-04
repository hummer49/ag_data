
# Import the database utility function
from utils.db_connector import get_db_connection

# Placeholder functions for the ETL stages (these will be built out later)
def run_extraction(connection):
    """Placeholder for extraction logic."""
    print("STEP 1: Starting Data Extraction...")
    # In the next step, this will call functions from etl/extract.py
    # Example: raw_data = extract_data_from_xlsx()
    return "Extracted Data Placeholder"

def run_transformation(data):
    """Placeholder for transformation logic."""
    print("STEP 2: Starting Data Transformation...")
    # In the next step, this will call functions from etl/transform.py
    # Example: transformed_data = clean_and_normalize(data)
    return "Transformed Data Placeholder"

def run_loading(connection, data):
    """Placeholder for loading logic."""
    print("STEP 3: Starting Data Loading to PostgreSQL...")
    # In the next step, this will call functions from etl/load.py
    # Example: load_data_to_psql(connection, data)
    print("Loading complete.")


def main():
    """
    Main orchestration function for the ETL pipeline.
    """
    db_connection = None
    try:
        # 1. ESTABLISH CONNECTION
        # This calls the function you wrote in db_connector.py
        db_connection = get_db_connection()

        # 2. RUN ETL STAGES
        extracted_data = run_extraction(db_connection)
        transformed_data = run_transformation(extracted_data)
        run_loading(db_connection, transformed_data)

        print("\nETL Pipeline execution finished successfully!")

    except Exception as e:
        print(f"\nETL Pipeline failed! Error: {e}")
        
    finally:
        # 3. CLOSE CONNECTION
        if db_connection:
            db_connection.close()
            print("Database connection closed.")


if __name__ == "__main__":
    main()