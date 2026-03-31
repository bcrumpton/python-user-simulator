import json
from datetime import datetime, timezone
from uuid import uuid4
from db import get_connection
from models import UserProfile

def emit_event(user: UserProfile, event_type: str, properties: dict = {}) -> None:
  conn = get_connection()
  cursor = conn.cursor()
  cursor.execute("""
    INSERT INTO raw_events (event_id, user_id, event_type, variant, timestamp, properties) VALUES (%s, %s, %s, %s, %s, %s)
  """, (
    str(uuid4()),
    user.user_id,
    event_type,
    user.variant,
    datetime.now(timezone.utc),
    json.dumps(properties)
  ))

  conn.commit()
  cursor.close()
  conn.close()