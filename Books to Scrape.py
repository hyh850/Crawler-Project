import requests
from bs4 import BeautifulSoup
import csv

base_url = "http://books.toscrape.com/"

datas = []
rating_map = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5
}
page = 1
while True:
    url = f"{base_url}catalogue/page-{page}.html"
    print(f"正在爬取：{url}")
    r = requests.get(url)

    soup = BeautifulSoup(r.text, "lxml")
    lists = soup.find_all("article", class_="product_pod")
    for book in lists:
        title = book.find("h3").find("a").get_text()
        price = book.find("p", class_="price_color").get_text()
        rating_class = book.find("p", class_="star-rating")["class"][1]
        rating = rating_map.get(rating_class, 0)
        datas.append({"title": title, "price": price, "rating": rating})
    next_page = soup.find("li", class_="next")
    if next_page:
        page += 1
    else:
        break
with open("books.csv", mode="w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=["title", "price", "rating"])
    writer.writeheader()
    for book in datas:
        writer.writerow(book)
