# CodeAlpha - Web Scraping Project
# Author: Maneesh Raj
# Description: Scrapes quotes and authors from quotes.toscrape.com and saves them in CSV.

import requests
from bs4 import BeautifulSoup
import pandas as pd

# Step 1: Website ka URL
url = "https://quotes.toscrape.com/"

# Step 2: Request bhejna
response = requests.get(url)
soup = BeautifulSoup(response.text, 'html.parser')

# Step 3: Data extract karna
quotes = []
authors = []

for quote in soup.find_all('span', class_='text'):
    quotes.append(quote.get_text())

for author in soup.find_all('small', class_='author'):
    authors.append(author.get_text())

# Step 4: Data ko DataFrame me convert karna
df = pd.DataFrame({"Quote": quotes, "Author": authors})

# Step 5: CSV me save karna
df.to_csv("quotes.csv", index=False, encoding="utf-8")
print("✅ Scraping complete! Data saved to quotes.csv")
