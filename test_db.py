import psycopg2
import os
from dotenv import load_dotenv

load_dotenv() # Load the DATABASE_URL from .env

try:
    # Try to connect
    url = os.getenv("DATABASE_URL")
    print(f"Attempting to connect to: {url}")
    
    conn = psycopg2.connect(url)
    print("✅ Success! You are connected to the database.")
    conn.close()
    
except Exception as e:
    print("❌ Error connecting:")
    print(e)
    print("\nTip: Check your password and ensure the database 'chatbot_db' exists.")
    