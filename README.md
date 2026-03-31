# User Simulator

Simulates e-commerce user sessions and emits events to a PostgreSQL database. Useful for generating synthetic data to test analytics pipelines or A/B testing infrastructure.

## What it does

Each simulated user is assigned a random device, purchase intent, and A/B test variant. They then move through an e-commerce funnel — from page view to product view, add to cart, and checkout — with probabilities driven by their intent level.

Events are written to a `raw_events` table in PostgreSQL.

### A/B variants

| Variant | Conversion rate |
|---|---|
| control | 5% |
| treatment | 8% |

### Intent levels

| Intent | Product view | Add to cart | Checkout |
|---|---|---|---|
| high | 80% | 60% | 90% |
| medium | 50% | 30% | 60% |
| low | 20% | 10% | 30% |

## Setup

**Prerequisites:** Python 3.10+, PostgreSQL

1. Clone the repo and install dependencies:
   ```bash
   pip install -e .
   ```

2. Copy the environment template and fill in your database URL:
   ```bash
   cp .env.example .env
   ```

3. Run the simulator:
   ```bash
   python main.py
   ```

   You'll be prompted to optionally clear existing data and choose how many users to simulate.

## Database schema

```sql
CREATE TABLE raw_events (
    event_id    TEXT PRIMARY KEY,
    user_id     TEXT NOT NULL,
    event_type  TEXT NOT NULL,
    variant     TEXT NOT NULL,
    timestamp   TIMESTAMP NOT NULL,
    properties  JSONB
);
```

### Event types

| Event | Properties |
|---|---|
| `session_start` | — |
| `page_view` | `page` |
| `product_view` | `page`, `product_id` |
| `add_to_cart` | `product_id`, `price` |
| `checkout_complete` | `order_value` |
