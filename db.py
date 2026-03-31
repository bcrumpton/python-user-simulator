import psycopg2
import os
from dotenv import load_dotenv

load_dotenv();

DB_URL = os.getenv("DB_URL")

print(f"{DB_URL}");

def get_connection():
  return psycopg2.connect(DB_URL)

def setup_database():
  conn = get_connection()
  cursor = conn.cursor()
  cursor.execute("""
    CREATE TABLE IF NOT EXISTS raw_events (
        event_id     TEXT PRIMARY KEY,
        user_id      TEXT NOT NULL,
        event_type   TEXT NOT NULL,
        variant      TEXT NOT NULL,
        timestamp    TIMESTAMP NOT NULL,
        properties   JSONB
    )
  """)
  conn.commit()
  cursor.close()
  conn.close()