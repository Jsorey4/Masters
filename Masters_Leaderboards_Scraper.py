import requests as req
import json
import os
from datetime import datetime

def save_as_json(json_data, file_name):
    save_path = os.path.dirname(__file__)
    file_path = os.path.join(save_path, file_name + ".json")
    with open(file_path, "w") as file:
        json.dump(json_data, file, indent=2)

# Need to build function to check to see if the current year's Masters is active. Typically scheduled for the first full week in April.

# This will pull the information for the Masters
def masters_scrape():
    headers = {
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }
    curr_year = datetime.now().year
    url = f"https://www.masters.com/en_US/scores/feeds/{curr_year}/scores.json"
    try:
        # Set a timeout (in seconds) for the request
        response = req.get(url, headers=headers, timeout=10)  # Adjust the timeout as needed
        response.raise_for_status()  # Raise an exception for HTTP errors (4xx/5xx)
        data = response.json()  # Parse JSON from the response
        # print(response.text)
        save_as_json(data, f"{curr_year}_Masters_Leaderboard") # File name is entered in this line. Note: The '.json' file extension is accounted for in the save_as_json function above. 
    except req.exceptions.ReadTimeout:
        print("The request timed out. Please try again later.")
    except req.exceptions.RequestException as e:
        print(f"An error occurred: {e}")
masters_scrape()
