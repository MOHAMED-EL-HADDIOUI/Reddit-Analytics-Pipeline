import configparser
import os
import pandas as pd
import psycopg2
from sqlalchemy import create_engine
import sys
from validation import validate_input

"""
Loads CSV data into PostgreSQL database for Reddit Analytics Pipeline.
"""

# Read Configuration File
parser = configparser.ConfigParser()
script_path = os.path.dirname(os.path.abspath(__file__))
config_file = "configuration.conf"
parser.read(f"{script_path}/{config_file}")

# PostgreSQL Configuration
DB_NAME = os.getenv("POSTGRES_DB", parser.get("postgres_config", "db_name", fallback="reddit_analytics_pipeline"))
DB_USER = os.getenv("POSTGRES_USER", parser.get("postgres_config", "db_user", fallback=""))
DB_PASSWORD = os.getenv("POSTGRES_PASSWORD", parser.get("postgres_config", "db_password", fallback=""))
DB_HOST = os.getenv("POSTGRES_HOST", parser.get("postgres_config", "db_host", fallback="postgres"))
DB_PORT = os.getenv("POSTGRES_PORT", parser.get("postgres_config", "db_port", fallback="5432"))

# Data directory
DATA_DIR = os.path.join(script_path, "..", "..", "data")

def create_table():
    """Create the reddit_posts table if it doesn't exist"""
    conn = psycopg2.connect(
        dbname=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD,
        host=DB_HOST,
        port=DB_PORT
    )
    cur = conn.cursor()
    
    create_table_query = """
    CREATE TABLE IF NOT EXISTS reddit_posts (
        id VARCHAR(255) PRIMARY KEY,
        title TEXT,
        score INTEGER,
        num_comments INTEGER,
        author VARCHAR(255),
        created_utc TIMESTAMP,
        url TEXT,
        upvote_ratio FLOAT,
        over_18 BOOLEAN,
        edited BOOLEAN,
        spoiler BOOLEAN,
        stickied BOOLEAN,
        extraction_date DATE
    );
    """
    
    cur.execute(create_table_query)
    conn.commit()
    cur.close()
    conn.close()

def load_to_postgres(csv_file):
    """Load data from CSV to PostgreSQL"""
    try:
        # Read CSV file
        df = pd.read_csv(csv_file)
        
        # Add extraction date
        df['extraction_date'] = pd.to_datetime(os.path.basename(csv_file).split('.')[0])
        
        # Create SQLAlchemy engine
        engine = create_engine(
            f'postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}'
        )
        
        # Load data to PostgreSQL
        df.to_sql('reddit_posts', engine, if_exists='append', index=False)
        
        print(f"Successfully loaded data from {csv_file} to PostgreSQL")
        
    except Exception as e:
        print(f"Error loading data to PostgreSQL: {e}")
        sys.exit(1)

def main():
    """Main function to load data to PostgreSQL"""
    try:
        # Get the date from command line argument
        date_str = sys.argv[1]
        validate_input(date_str)
        
        # Create table if it doesn't exist
        create_table()
        
        # Load data to PostgreSQL
        csv_file = os.path.join(DATA_DIR, f"{date_str}.csv")
        if os.path.exists(csv_file):
            load_to_postgres(csv_file)
        else:
            print(f"CSV file {csv_file} does not exist")
            sys.exit(1)
            
    except Exception as e:
        print(f"Error in main function: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main() 