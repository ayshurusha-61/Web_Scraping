import requests
import pandas as pd
from bs4 import BeautifulSoup

url = "https://books.toscrape.com/"

response = requests.get(url)

soup = BeautifulSoup(response.text, "html.parser")

print(soup.title.text)

books = []

for book in soup.select(".product_pod"):

    name = book.h3.a["title"]

    price = book.select_one(".price_color").text

    rating = book.p["class"][1]

    availability = book.select_one(
        ".availability"
    ).text.strip()

    books.append({
        "Book Name": name,
        "Price": price,
        "Rating": rating,
        "Availability": availability
    })

df = pd.DataFrame(books)

df.head()

all_books = []

url = "https://books.toscrape.com/"

while url:

    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    for book in soup.select(".product_pod"):

        all_books.append({
            "Book Name": book.h3.a["title"],
            "Price": book.select_one(".price_color").text,
            "Rating": book.p["class"][1],
            "Availability": book.select_one(
                ".availability"
            ).text.strip()
        })

    next_page = soup.select_one("li.next a")

    if next_page:
        url = requests.compat.urljoin(url, next_page["href"])
    else:
        url = None

df = pd.DataFrame(all_books)

df.head()

df.to_csv("books_data.csv", index=False)

print("Total Books:", len(df))
print("CSV file saved successfully!")