import requests

def get_all_categories(site):
    page = 1
    categories = []

    while True:
        r = requests.get(
            f"{site}/wp-json/wp/v2/product_cat",
            params={"per_page": 100, "page": page},
            timeout=15
        )
        if r.status_code != 200:
            break

        data = r.json()
        if not data:
            break

        categories.extend(data)
        page += 1

    return categories


def get_products_by_category(site, category_id):
    page = 1
    products = []

    while True:
        r = requests.get(
            f"{site}/wp-json/wc/store/products",
            params={"category": category_id, "per_page": 100, "page": page},
            timeout=15
        )
        if r.status_code != 200:
            break

        data = r.json()
        if not data:
            break

        products.extend(data)
        page += 1

    return products


def normalize(site):
    domain = site.replace("https://", "").replace("http://", "")
    final = []

    for cat in get_all_categories(site):
        for p in get_products_by_category(site, cat["id"]):
            images = p.get("images", [])[:2]

            final.append({
                "platform": "woocommerce",
                "domain": domain,
                "category_id": cat["id"],
                "category_name": cat["name"],
                "product_id": p["id"],
                "product_name": p["name"],
                "product_url": p["permalink"],
                "price": p["prices"]["price"],
                "currency": p["prices"]["currency_code"],
                "in_stock": p["is_in_stock"],
                "images": [i["src"] for i in images]
            })

    return final
