import pymongo
import requests
from bs4 import BeautifulSoup
import os
os.environ['NO_PROXY'] = 'douban.com'
url = "https://movie.douban.com/top250?start=0&filter="

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36 SLBrowser/9.0.8.3131 SLBChan/103 SLBVPV/64-bit",
    "Cookie": "dbcl2=250697316:+GmFMTfWM84; bid=lR617ASBmTQ"
}
client = pymongo.MongoClient(host="localhost", port=27017)
db = client.crawler
collection = db.demo2
datas = []
for page in range(10):
    url = f"https://movie.douban.com/top250?start={page * 25}&filter="
    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.text, "html.parser")
    lists = soup.find_all("div", class_="item")
    for list_ in lists:
        title = list_.find("span", class_="title").text
        score = list_.find("span", class_="rating_num").text
        src = list_.find("img").attrs.get("src")
        rank = list_.find("div", class_="pic").find("em").text
        datas.append({
            "rank": rank,
            "title": title,
            "score": score,
            "src": src
        })
print(len(datas))
collection.insert_many(datas)
