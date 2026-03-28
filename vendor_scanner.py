import requests
import csv
import os

# Always load vendor_list.csv from the same folder as this script
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.join(BASE_DIR, "vendor_list.csv")

def check_vendor_hygiene(url):
    try:
        # We use a timeout so the script doesn't hang on broken vendors
        response = requests.get(url, timeout=5)
        has_https = url.startswith("https")

        # HSTS header check (Crucial for GRC/Compliance)
        has_hsts = "Strict-Transport-Security" in response.headers
        
        score = 100
        if not has_https:
            score -= 50
        if not has_hsts:
            score -= 20
        
        return score, "Low Risk" if score > 70 else "High Risk"

    except Exception:
        return 0, "CONNECTION_ERROR"


print(f"{'VENDOR':<20} | {'SCORE':<5} | {'RATING':<10} | {'STATUS'}")
print("-" * 60)

with open(CSV_PATH, mode='r') as file:
    reader = csv.DictReader(file)
    for row in reader:
        score, rating = check_vendor_hygiene(row['url'])
        print(f"{row['vendor_name']:<20} | {score:<5} | {rating:<10} | {row['criticality']} Priority")