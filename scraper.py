import requests
from bs4 import BeautifulSoup
import pandas as pd

data = []

for page in range(1,4): #first 3 pages
    if page == 1:
        url = "https://books.toscrape.com/"
    else:
        url = f"https://books.toscrape.com/catalogue/page-{page}.html"
    
    response = requests.get(url)

    soup = BeautifulSoup(response.text, "html.parser")

    books = soup.find_all("article", class_="product_pod")   

    for book in books:
        title = book.h3.a["title"]
        price = book.find("p", class_="price_color").text.strip().replace("Â£","") 


        rating_class = book.find("p")["class"]
        rating = rating_class[1]  # e.g. One, Two, Three

        data.append([title, price, rating])


df = pd.DataFrame(data, columns=["Title", "Price", "Rating"])

df.to_excel("books.xlsx", index=False)
df.to_csv("books.csv", index=False)
