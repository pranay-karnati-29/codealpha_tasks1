import requests
from bs4 import BeautifulSoup
import pandas as pd

# URL to scrape (Example: Quotes Website - Public & Legal to Scrape)
url = "http://quotes.toscrape.com/"

response = requests.get(url)

# Check if site is reachable
if response.status_code == 200:
    soup = BeautifulSoup(response.text, "html.parser")

    quotes_list = []

    # Extract quote text and author
    quotes = soup.find_all("div", class_="quote")

    for quote in quotes:
        text = quote.find("span", class_="text").text.strip()
        author = quote.find("small", class_="author").text.strip()
        tags = [tag.text for tag in quote.find_all("a", class_="tag")]

        quotes_list.append({
            "Quote": text,
            "Author": author,
            "Tags": ", ".join(tags)
        })

    # Convert to CSV
    df = pd.DataFrame(quotes_list)
    df.to_csv("quotes_dataset.csv", index=False)
    print("Dataset created successfully: quotes_dataset.csv")

else:
    print("Failed to retrieve webpage")
