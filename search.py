def search_laptops(data, keyword):
    return [item for item in data if keyword.lower() in item["Title"].lower()]