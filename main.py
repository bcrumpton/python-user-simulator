import random
from db import setup_database, get_connection
from users import generate_user
from events import emit_event

INTENT_FUNNEL = {
  "high":   {"product_view": 0.8, "add_to_cart": 0.6, "checkout_complete": 0.9},
  "medium": {"product_view": 0.5, "add_to_cart": 0.3, "checkout_complete": 0.6},
  "low":    {"product_view": 0.2, "add_to_cart": 0.1, "checkout_complete": 0.3},
}

def simulate_user(user):
  funnel = INTENT_FUNNEL[user.intent]

  emit_event(user, "session_start")
  emit_event(user, "page_view", {"page": "/home"})

  if random.random() < funnel["product_view"]:
    emit_event(user, "product_view", {"page": "/product", "product_id": "prod_001"})

    if random.random() < funnel["add_to_cart"]:
      emit_event(user, "add_to_cart", {"product_id": "prod_001", "price": 49.99})

      if random.random() < user.conversion_prob:
         emit_event(user, "checkout_complete", {"order_value": 49.99})

def main():
  setup_database()

  clear = input("Clear existing data before running? (y/n): ")
  if clear.lower() == "y":
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("TRUNCATE raw_events")
    conn.commit()
    cursor.close()
    conn.close()

  while True:
    try:
      user_count = int(input("How many users would you like to simulate?: "))
      break
    except ValueError:
      print("Error: Please enter an integer")

  for i in range(user_count):
    user = generate_user()
    simulate_user(user)
    print(f"Simulated user {i + 1}/{user_count} - variant: {user.variant}, intent: {user.intent}")

if __name__ == "__main__":
  main()