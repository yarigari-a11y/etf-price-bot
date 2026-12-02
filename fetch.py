import urllib.request
import re
import csv
from datetime import datetime
from zoneinfo import ZoneInfo

TICKERS = ["0162Z0", "237350", "379810", "395160", "0072R0", "0043B0"]

rows = [["TICKER", "LAST_CLOSE", "MA60", "UPDATED_AT"]]
now_str = datetime.now(ZoneInfo("Asia/Seoul")).strftime("%Y-%m-%d %H:%M")

for t in TICKERS:
    url = f"https://fchart.stock.naver.com/sise.nhn?symbol={t}&timeframe=day&count=65&requestType=0"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    
    try:
        html = urllib.request.urlopen(req, timeout=10).read().decode("euc-kr", errors="ignore")
        closes = [int(m) for m in re.findall(r'data="\d+\|\d+\|\d+\|\d+\|(\d+)\|\d+"', html)]
        
        if closes:
            last_close = closes[-1]
            ma60 = round(sum(closes[-60:]) / len(closes[-60:]), 1)
            rows.append([t, last_close, ma60, now_str])
    except Exception as e:
        print(f"Error fetching {t}: {e}")

with open("market_prices.csv", "w", newline="", encoding="utf-8") as f:
    csv.writer(f).writerows(rows)
