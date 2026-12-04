# Web Scraping

## About the Project

This project is based on web scraping using Python. It collects book information from [Books to Scrape](https://books.toscrape.com/), including book names, prices, ratings, and availability.

The collected information is organized into a table and saved in a CSV file using Pandas.

## What is Web Scraping?

Web scraping is the process of automatically extracting information from websites using a program. It helps collect large amounts of data without manually copying information from webpages.

## Why This Project?

The purpose of this project is to learn how to collect and organize data from websites automatically. Instead of checking each book manually, the Python script extracts the required details and stores them in a structured format.

## Technologies Used

- **Python** – Main programming language.
- **Requests** – Retrieves webpage content.
- **BeautifulSoup** – Extracts information from HTML.
- **Pandas** – Organizes the collected data and saves it as a CSV file.

## Book Images

### A Light in the Attic

![A Light in the Attic](<A Light in the Attic.jpeg>)

### Soumission

![Soumission](<Soumission.jpeg>)

### Tripping the Velvet

![Tripping the Velvet](<Tripping the Velvet.jpeg>)

## How It Works

1. Connects to the website using Requests.
2. Retrieves webpage content and parses it using BeautifulSoup.
3. Extracts book names, prices, ratings, and availability.
4. Stores the extracted details in a Python list.
5. Navigates through multiple pages using the Next Page link.
6. Converts the collected data into a Pandas DataFrame.
7. Saves the complete data into a CSV file.

## Installation and Execution

### 1. Clone the Repository

```bash
git clone https://github.com/ayshurusha-61/Web_Scraping.git
cd Web_Scraping
```

### 2. Install Required Libraries

```bash
pip install requests beautifulsoup4 pandas
```

### 3. Run the Python Script

```bash
python Web_Scraping.py
```

## Output

### 1. Scraped Book Details Table

The scraper extracts book information in the following format:

| Book Name | Price | Rating | Availability |
|---|---|---|---|
| A Light in the Attic | £51.77 | Three | In stock |
| Tipping the Velvet | £53.74 | One | In stock |
| Soumission | £50.10 | One | In stock |

### 2. Scraping Results

The script collects book details from all available pages and stores them in a Pandas DataFrame.

It displays:

- Total number of books scraped.
- CSV file saved successfully!

### 3. Generated CSV File

The collected data is saved in:

`books_data.csv`

The file contains the following columns:

- Book Name
- Price
- Rating
- Availability

The CSV file can be opened using Microsoft Excel or Google Sheets.

## Project Structure

```text
Web_Scraping/
│
├── Web_Scraping.py
├── A Light in the Attic.jpeg
├── Soumission.jpeg
├── Tripping the Velvet.jpeg
└── README.md
```

`books_data.csv` is generated after running the Python script.

## Conclusion

This project demonstrates how Python can be used to extract information from websites, scrape data across multiple pages, and store it in a structured CSV file.

**Website:** https://books.toscrape.com/
