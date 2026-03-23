import requests as req
import json
import os
from pathlib import Path
from datetime import datetime
import time
start_time = time.perf_counter()

def save_as_json(json_data, file_name):
    save_path = os.path.dirname(__file__)
    file_path = os.path.join(save_path, file_name + ".json")
    with open(file_path, "w") as file:
        json.dump(json_data, file, indent=2)

def curr_date():
    current_month_abbr = datetime.now().strftime("%b")
    current_year = datetime.now().strftime("%Y")
    return f"{current_month_abbr} {current_year}"

# This will pull the information for the Rankings
def rankings_scrape():
    headers = {
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }
    json_url = f"https://apiweb.owgr.com/api/owgr/rankings/getRankings"
    
    response = req.get(json_url, headers=headers, timeout=5)  # Adjust the timeout as needed
    rankings_data = response.json()  # Parse JSON from the response
    
    # Name and save the json file with the rankings data:
    save_as_json(rankings_data, f"{curr_date()} Masters_rankings")
    
rankings_scrape()

end_time = time.perf_counter()
print(f"Elapsed time: {end_time - start_time:.6f} seconds")
