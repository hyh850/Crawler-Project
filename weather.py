import time


import requests
from bs4 import BeautifulSoup

city_codes = {
    "北京": "101010100",
    "上海": "101020100",
    "广州": "101280101",

}

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36 SLBrowser/9.0.8.3131 SLBChan/103 SLBVPV/64-bit",
}
# print(city_codes.items())


datas = []
for city, code in city_codes.items():
    url = f"https://www.weather.com.cn/weather/{code}.shtml"
    respond = requests.get(url, headers=headers, timeout=10)
    respond.encoding = "utf-8"
    soup = BeautifulSoup(respond.text, "html.parser")
    lists = soup.find("ul", class_="t clearfix").find_all("li")
    for list_ in lists:
        day = list_.find("h1").text
        weather = list_.find("p", class_="wea").text
        temperature = list_.find("p", class_="tem").text.strip()
        wind_speed = list_.find("p", class_="win").find("i").text
        wind_dir = list_.find("p", class_="win").find("em").get("title", "无风向")

        datas.append({
            "city": city,
            "day": day,
            "weather": weather,
            "temperature": temperature,
            "wind_speed": wind_speed,
            "wind_dir": wind_dir
        })
        time.sleep(1)
for data in datas:
    print(data)
