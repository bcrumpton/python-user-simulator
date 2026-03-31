from dataclasses import dataclass

@dataclass
class UserProfile:
  user_id: str
  device: str # "mobile" or "desktop"
  intent: str # "high", "med" or "low"
  variant: str # "control" or "treatment"
  conversion_prob: float # ex: 0.05 for 5% chance of converting