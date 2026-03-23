# The Masters Bracket Project

## Background
This is a project I created for a friend that hosts a Masters bracket with a group of his friends.


## Set-up 
He tracks everything in Excel so this program is a mixture of:
1. Python to scrape data
2. Python (pandas) to clean data
3. Excel to display it

## Refresher
Since I only touch this project once per year, I need a quick refresher. So this section will double as my refresher and how the scripts work.

### Script Flow:
#### 1. Start with the OWG Rankings
We start by pulling the players' rankings from the OWG Rankings website.
This is done through the `requests` library and the function `rankings_scrape`
The rankings scrape will save everything into a JSON file

#### 2. Invitees Scrapper
We move on to pulling the invitees from the Masters website.
This is also done through the `requests` library and the function `invitees_scrape`
The data will also be saved into a JSON file. 

Note: There is a descrpency between the Masters data and the OWGR data. It's simply the unicode characters for the golfers names. For instance, The Masters will list out `Ludvig \u00c5berg` whereas OWGR will list `Ludvig Aberg`. 

#### 3. Clean & Merge data
`Masters_Analysis.ipynb` is the cleaning and merging file.
In 2025, I was using Excel's Powery Query function to handle the merging process, but I figured I should start breaking my habit of relying on Excel for items like this and use Python instead.

Since it's merging the files, it is also checking for duplicate names before making the final merge. While names are not the best unique identifier, I coupled it with the players Country of origin to help reduce the chance of having a duplicate name.

Also puts it into the OneDrive folder. 

#### 5. Masters Leaderboards
Once the Masters kicks off, I run the Leaderboards Scraper and DataCleaner files.

Good opportunity to have an automated script run this. Will work on this in 2027, as I just got a Raspberry Pi 5 that I'm going to see if I cannot use as a script hoster.


## Thought Process
### Normalizing the names
When dealing with the Invitees Scrapper, I chose to use the `str.replace()` method in 2025, but for this year (2026) there are more accents that I would have to check for so I ended up searching around and found that using the `unicodedata` library seemed to be a much better streamlined process as it has the `.normalize` method that helps future proof the project by simply stripping the accents from the letters. In combination with the `.encode` and `.decode` methods that allow me to keep everything in English lettering this should help alleviate all descripencies moving forward (as far as encodings are concerned).

### Cleaning the data
Chose a Jupyter Notebook so I can break apart the code easier and run individual snippets rather than the whole file.

## Future Additions
* I think I should make a class of golfers for easier data manipulations
