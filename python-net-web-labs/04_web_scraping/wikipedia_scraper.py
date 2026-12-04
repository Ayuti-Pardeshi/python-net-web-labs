import requests
from bs4 import BeautifulSoup

url = "https://wikipedia.org"
headers = {"User-Agent": "SimpleWikiReader/1.0"}

res = requests.get(url, headers=headers, timeout=10)
soup = BeautifulSoup(res.text, "html.parser")

content = soup.find("div", id="mw-content-text")

print("Title:", soup.find("h1", id="firstHeading").text)

first_para = next(
    p.get_text(" ", strip=True)
    for p in content.find_all("p")
    if p.get_text(strip=True)
)
print("\nFirst paragraph:", first_para)

print("\nLinks:")
wiki_links = [
    "https://wikipedia.org" + a["href"]
    for a in content.find_all("a", href=True)
    if a["href"].startswith("/wiki/") and ":" not in a["href"]
]

for link in wiki_links[:5]:
    print(link)
