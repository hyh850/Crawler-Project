import pymongo
import requests
from bs4 import BeautifulSoup

url = "https://book.douban.com/top250?start=25"

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36 SLBrowser/9.0.8.3131 SLBChan/103 SLBVPV/64-bit",
    "Cookie": "dbcl2=250697316:+GmFMTfWM84; bid=lR617ASBmTQ"
}

datas = []
for page in range(10):
    url = f"https://book.douban.com/top250?start={page*25}"
    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.text, "html.parser")
    lists = soup.find_all("tr", class_="item")
    for list_ in lists:
        title = list_.find("div", class_="pl2").find("a").text
        title = ' '.join(title.split())
        score = list_.find("span", class_="rating_nums").text
        src = list_.find("a", class_="nbg").find("img").attrs["src"]
        # rank = list_.find("div", class_="pic").find("em").text
        desc = list_.find("p", class_="pl").text.strip()
        datas.append({
            # "rank": rank,
            "title": title,
            "score": score,
            "desc": desc,
            "src": src
        })
for data in datas:
    print(data)
