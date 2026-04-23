# Book Scraper (Python Web Scraping Project)

##  Overview
This project is a simple Python web scraper that extracts book data from a website and saves it in a structured format.

It was built as part of my learning journey in Python web scraping.

---

## Features
- Extracts book titles
- Extracts prices (if available)
- Extracts ratings (if available)
- Stores data in CSV format
- Uses Python Requests and BeautifulSoup

---

##  Technologies Used
- Python
- Requests
- BeautifulSoup
- Pandas (optional for CSV export)

---

##  How It Works
1. Sends a request to the website
2. Parses HTML content
3. Finds book elements
4. Extracts required data
5. Saves data into a CSV file

---

##  Output Example
| Title | Price | Rating |
|------|------|--------|
| Book Name | $10 | 4.5 |

---

## ▶️ How to Run
```bash
python scraper.py
