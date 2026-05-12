import requests

APP_ID = "53e80aee"
API_KEY = "10efc2ef68d4204540d4a38bcc5cf28b"

def fetch_and_save_jobs(search_term="SOC Analyst", pages=3):
    for page in range(1, pages + 1):
        url = f"https://api.adzuna.com/v1/api/jobs/gb/search/{page}"
        params = {
            "app_id": APP_ID,
            "app_key": API_KEY,
            "what": search_term,
            "results_per_page": 20
        }

        response = requests.get(url, params=params)
        data = response.json()

        for job in data.get("results", []):
            payload = {
                "company": job.get("company", {}).get("display_name", "Unknown"),
                "role": job.get("title", "Unknown"),
                "status": "Found"
            }
            r = requests.post("http://127.0.0.1:8001/jobs", json=payload)
            print(f"✅ Added: {payload['company']} — {payload['role']}")

fetch_and_save_jobs("SOC Analyst")
# import requests

# APP_ID = "53e80aee"
# API_KEY = "10efc2ef68d4204540d4a38bcc5cf28b"

# url = "https://api.adzuna.com/v1/api/jobs/gb/search/1"
# params = {
#     "app_id": APP_ID,
#     "app_key": API_KEY,
#     "what": "SOC Analyst",
#     "results_per_page": 20
# }

# response = requests.get(url, params=params)
# print("Status code:", response.status_code)
# print("Response:", response.json())