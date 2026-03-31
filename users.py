import random
import hashlib
from uuid import uuid4
from models import UserProfile

# print(random.choices(["mobile", "desktop"], weights=[65,35])[0])

CONVERSION_RATES = {
  "control": 0.05,
  "treatment": 0.08
}

def assign_variant(user_id: str) -> str: 
  hash_value = int(hashlib.md5(user_id.encode()).hexdigest(), 16)
  return "treatment" if hash_value % 2 == 0 else "control"

def generate_user() -> UserProfile:
  user_id = str(uuid4())
  device = random.choices(["mobile", "desktop"], weights=[65,35])[0]
  intent = random.choices(["high", "medium", "low"], weights=[20, 50, 30])[0]
  variant = assign_variant(user_id)
  conversion_prob = CONVERSION_RATES[variant]

  return UserProfile(
    user_id = user_id,
    device = device,
    intent = intent,
    variant = variant,
    conversion_prob = conversion_prob
  )