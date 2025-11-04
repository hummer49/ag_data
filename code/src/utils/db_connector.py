import configparser
from pathlib import Path
import psycopg2

temp_config_path = Path(__file__).resolve().parent.parent.parent.parent / 'config' / 'secrets.ini'
print(f"DEBUG: Calculated Config Path: {temp_config_path}")

def get_db_connection(config_file='secrets.ini', section='postgresql'):
    """
    Reads database configuration from the specified INI file and returns a
    psycopg2 database connection object.

    Args:
        config_file (str): The name of the configuration file.
        section (str): The section within the config file containing DB parameters.

    Returns:
        psycopg2.connection: A connection object to the PostgreSQL database.
        
    Raises:
        Exception: If the connection fails.
    """
    # 1. Initialize the parser
    parser = configparser.ConfigParser()
    
    # 2. Define the path to the config file (assuming it's in the root config/ folder)
    config_path = Path(__file__).resolve().parent.parent.parent.parent / 'config' / config_file
    
    # 3. Read the configuration file
    parser.read(config_path)

    db_params = {}
    if parser.has_section(section):
        # 4. Extract parameters into a dictionary
        for param in parser.items(section):
            db_params[param[0]] = param[1]
    else:
        raise Exception(f'Section {section} not found in the {config_file} file.')

    # 5. Connect to the PostgreSQL database
    try:
        print("Attempting to connect to the PostgreSQL database...")
        conn = psycopg2.connect(**db_params)
        print("Connection successful.")
        return conn
        
    except (Exception, psycopg2.Error) as error:
        print(f"Error while connecting to PostgreSQL: {error}")
        # In a real pipeline, you would likely log this and raise the exception
        raise error

# --- Example Usage (Optional: can be removed once integration is complete) ---
if __name__ == '__main__':
    try:
        # Test the connection
        connection = get_db_connection()
        
        # Perform a simple query (e.g., check the database version)
        cursor = connection.cursor()
        cursor.execute("SELECT version();")
        db_version = cursor.fetchone()
        print(f"PostgreSQL database version: {db_version[0]}")
        
        # Close the cursor and connection
        cursor.close()
        connection.close()
        
    except Exception as e:
        print(f"Failed to establish or test the connection: {e}")