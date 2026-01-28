import requests
from bs4 import BeautifulSoup

HEADERS = {"User-Agent": "Mozilla/5.0"}

def get_morningstar_data(fid):
    url = f"https://www.morningstar.es/es/funds/snapshot/snapshot.aspx?id={fid}"
    r = requests.get(url, headers=HEADERS, timeout=15)
    if r.status_code != 200:
        return None

    soup = BeautifulSoup(r.text, "html.parser")

    def safe(sel):
        e = soup.select_one(sel)
        return e.text.strip() if e else "N/D"

    return {
        "name": safe("h1"),
        "rating": safe(".ratingnumber"),
        "ter": safe("span#OngoingCharge"),
        "country": safe("span#FundCountry"),
        "return_1y": safe("td[data-title='1 Year']"),
        "return_3y": safe("td[data-title='3 Year']"),
        "return_5y": safe("td[data-title='5 Year']"),
    }
