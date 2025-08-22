import requests
from bs4 import BeautifulSoup

def scrape_webscraper_site():
    url = "http://webscraper.io/test-sites/e-commerce/static/computers/laptops"
    res = requests.get(url)
    soup = BeautifulSoup(res.text, 'html.parser')
    products = []

    for item in soup.select("div.thumbnail"):
        title = item.select_one("a.title").text.strip()
        price = item.select_one("h4.price").text.replace("$", "")
        description = item.select_one("p.description").text.strip()
        rating = len(item.select("div.ratings span.glyphicon-star"))

        products.append({
            "Title": title,
            "Price": float(price),
            "Rating": rating,
            "Description": description
        })
    return products