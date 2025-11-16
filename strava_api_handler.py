import requests
from datetime import datetime
import json
from tokens import TOKEN

url = "https://www.strava.com/api/v3/athlete/activities"


min_date = datetime(2024, 1, 1).timestamp()
max_date = datetime(2025, 1, 1).timestamp()

out = []
for i in range(1, 20):
    print(f"On page {i}...")

    params = {"after": min_date,
            "before": max_date,
            "page":i,
            "per_page": 30}
    headers = {"Authorization": f"Bearer {TOKEN}"}


    response = requests.get(url, params=params, headers=headers)

    response_list = response.json()

    if not response_list:
        print(f"No more activities on page {i}.")
        break

    out += response_list

with open("sample_data.json", "w") as f:
    json.dump(out, f, indent=2)

