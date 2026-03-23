import requests as req
import json
import os
from datetime import datetime
import pandas as pd # type: ignore
import numpy as np # type: ignore
import re

curr_year = datetime.now().year

def save_as_json(json_data, file_name):
    save_path = "/Users/jsorey/Documents/Programming/Projects/Masters"
    file_path = os.path.join(save_path, file_name + ".json")
    with open(file_path, "w") as file:
        json.dump(json_data, file, indent=2)

# Need to build function to check to see if the current year's Masters is active. Typically scheduled for the first full week in April.

# This will pull the information for the Masters
def masters_scrape():
    headers = {
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }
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


Leaderboard_file_to_open = f"{curr_year}_Masters_Leaderboard.json"
current_working_directory = os.getcwd()
open_file = os.path.join(current_working_directory, Leaderboard_file_to_open)
with open(open_file) as Leaderboards_json:
    Leaderboards_data = json.load(Leaderboards_json)

player_data = Leaderboards_data["data"]["player"]

expression = re.compile(r"^round\d+$") # Regex to search for "round" + any number of digits ("round1", "round2", "round3", etc...)

for player in player_data: # Loop through each 'player' key in the .json file
    for key in list(player.keys()):  # list() to avoid modifying dict while iterating
        if expression.match(key) and isinstance(player[key], dict): # Utilizing RegEx to loop through each 'roundX' key
            player[key] = player[key].get("total") # Removes the unnessary data within the 'roundX' dictionaries

Leaderboards_df = pd.DataFrame(player_data)

keep_cols = ['id', 'first_name','last_name','full_name','countryName','status','newStatus', 'active','intl','today','topar','thru','round1','round2','round3','round4']
Leaderboards_df = Leaderboards_df[keep_cols]

Leaderboards_df.columns = Leaderboards_df.columns.str.title()

Leaderboards_df.rename(columns={'Id':'ID','First_Name':'First Name','Last_Name':'Last Name','Full_Name':'Full Name','Countryname':'Country','Topar':'To Par'}, inplace=True)

round_cols = ["Round1", "Round2", "Round3", "Round4"]
int_cols = Leaderboards_df[round_cols].apply(pd.to_numeric)
Leaderboards_df["Total"] = int_cols.sum(axis=1, skipna=True)

masters_excel = pd.ExcelFile("/Users/jsorey/Library/CloudStorage/OneDrive-Personal/Master's Project/2025 Masters.xlsx")

with pd.ExcelWriter(masters_excel, mode='a', if_sheet_exists='replace') as writer:
    Leaderboards_df.to_excel(writer, sheet_name="Leaderboard", index=False)