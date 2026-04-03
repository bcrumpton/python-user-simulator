import psycopg2
import os
from dotenv import load_dotenv
from statsmodels.stats.proportion import proportions_ztest

load_dotenv()

def fetch_results():
    conn = psycopg2.connect(os.getenv("DB_URL"))
    cursor = conn.cursor()
    cursor.execute("""
        SELECT variant, total_users, conversions, conversion_rate
        FROM public.mart_experiment_results
        ORDER BY variant
    """)
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return {row[0]: {"total": row[1], "conversions": row[2], "rate": row[3]} for row in rows}

def run_analysis():
    results = fetch_results()

    control = results["control"]
    treatment = results["treatment"]

    print(f"\n{'Variant':<12} {'Users':>8} {'Conversions':>12} {'Rate':>8}")
    print("-" * 44)
    for variant, data in results.items():
        print(f"{variant:<12} {data['total']:>8} {data['conversions']:>12} {float(data['rate']):>8.2%}")

    counts = [treatment["conversions"], control["conversions"]]
    nobs = [treatment["total"], control["total"]]
    stat, p_value = proportions_ztest(counts, nobs)

    print(f"\nZ-statistic: {stat:.4f}")
    print(f"P-value:     {p_value:.4f}")

    if p_value < 0.05:
        lift = (float(treatment["rate"]) - float(control["rate"])) / float(control["rate"])
        print(f"\nResult: Statistically significant (p < 0.05)")
        print(f"Treatment lifted conversion rate by {lift:.1%} over control")
    else:
        print(f"\nResult: Not statistically significant (p >= 0.05)")

if __name__ == "__main__":
    run_analysis()
