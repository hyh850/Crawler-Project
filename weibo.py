from email.header import Header

import requests
from bs4 import BeautifulSoup

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36 SLBrowser/9.0.8.3131 SLBChan/103 SLBVPV/64-bit",
    "Cookie": "SUB=_2AkMeqWJ8f8NxqwFRm_wTxWrnb4p-ywnEieKo9ZOnJRMxHRl-yT8Xqh0ftRB6NSlMkzcNmUCJEhISTtID3cHBcu8b7Gff; SUBP=0033WrSXqPxfM72-Ws9jqgMF55529P9D9WhOWkLucMyxCeiEwx4kB6Np; _s_tentry=www.baidu.com; UOR=www.baidu.com,s.weibo.com,www.baidu.com; Apache=5613127763945.069.1777724768270; SINAGLOBAL=5613127763945.069.1777724768270; ULV=1777724768272:1:1:1:5613127763945.069.1777724768270:"
}

url = "https://s.weibo.com/top/summary?cate=realtimehot"
response = requests.get(url, headers=headers)
soup = BeautifulSoup(response.text, "html.parser")
lists = soup.select("tbody tr")
data = []
i = 1
for tr in lists:
    rank_tag = tr.select_one("td.td-01.ranktop")
    title_tag = tr.select_one("td.td-02 a")
    hot_tag = tr.select_one("td.td-02 span")

    if not rank_tag or not title_tag or not hot_tag:
        continue

    rank = rank_tag.get_text()
    title = title_tag.get_text()
    hot = hot_tag.get_text()
    i += 1
    data.append({
        "排名": rank,
        "标题": title,
        "热搜": hot
    })
for list in data:
    print(list)
