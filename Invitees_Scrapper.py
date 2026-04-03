import requests as req
import json
import os
from datetime import datetime
import unicodedata

def save_as_json(json_data, file_name):
    save_path = os.path.dirname(__file__)
    file_path = os.path.join(save_path, file_name + ".json")
    with open(file_path, "w") as file:
        json.dump(json_data, file, indent=2)
        
def invitees_scrape():
    headers = {
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }
    curr_year = datetime.now().year
    url = f"https://www.masters.com/en_US/cms/feeds/players/{curr_year}/invitees.json"
    try:
        # Set a timeout (in seconds) for the request
        response = req.get(url, headers=headers, timeout=10)  # Adjust the timeout as needed
        response.raise_for_status()  # Raise an exception for HTTP errors (4xx/5xx)
        data = response.json()  # Parse JSON from the response
        print(response.text)
        # save_as_json(data, f"Masters_invitees_{curr_year}") # File name is entered in this line
    except req.exceptions.ReadTimeout:
        print("The request timed out. Please try again later.")
    except req.exceptions.RequestException as e:
        print(f"An error occurred: {e}")
# invitees_scrape()

# ~~~~~~~~~~~~~~~~~~~~~~~~~~ Testing Area ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# string1 = "\u00c5berg"

# # print(string1)

# # string1 = string1.replace("\u00c5", "A") # "\u00c5" is unicode for "Å"

# # print(string1)

# string2 = "\u00f8uch"

# # print(string2)

# # string2 = string2.replace("\u00f8", "o") # "\u00f8" is unicode for "ø"

# # print(string2)

# string3 = string1 + " " + string2

# print(string3)

# string3 = string3.replace("\u00f8", "o").replace("\u00c5", "A")

# string4 = unicodedata.normalize('NFKD', string3).encode('ascii', 'ignore').decode('ascii')

# print(string3, string4)

# ~~~~~~~~~~~~~~~~~~~~~~~~~~ Testing Area ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~