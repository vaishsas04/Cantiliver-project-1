from flask import Flask, render_template_string, request
from scraper import scrape_webscraper_site
from search import search_laptops

app = Flask(__name__)
laptop_data = scrape_webscraper_site()

HTML_TEMPLATE = """
<!doctype html>
<title>Laptop Search</title>
<h2>Search Laptops</h2>
<form method="post">
  <input name="query" placeholder="Enter keyword">
  <input type="submit">
</form>
<ul>
{% for item in results %}
  <li><strong>{{ item['Title'] }}</strong> - ${{ item['Price'] }} - Rating: {{ item['Rating'] }} stars<br>
  {{ item['Description'] }}</li>
{% endfor %}
</ul>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    results = laptop_data
    if request.method == "POST":
        query = request.form["query"]
        results = search_laptops(laptop_data, query)
    return render_template_string(HTML_TEMPLATE, results=results)

if __name__ == "__main__":
    app.run(debug=True)