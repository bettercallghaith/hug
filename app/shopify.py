import requests

def get_all_products(site):
    page = 1
    products = []

    while True:
        r = requests.get(
            f"{site}/products.json",
            params={"limit": 250, "page": page},
            timeout=15
        )
        if r.status_code != 200:
            break

        data = r.json().get("products", [])
        if not data:
            break

        products.extend(data)
        page += 1

    return products


def normalize(site):
    domain = site.replace("https://", "").replace("http://", "")
    final = []

    for p in get_all_products(site):
        images = p.get("images", [])[:2]
        variants = p.get("variants", [])
        in_stock = any(v.get("available") for v in variants)

        final.append({
            "platform": "shopify",
            "domain": domain,
            "category_id": None,
            "category_name": None,
            "product_id": p["id"],
            "product_name": p["title"],
            "product_url": f"{site}/products/{p['handle']}",
            "price": variants[0]["price"] if variants else None,
            "currency": None,
            "in_stock": in_stock,
            "images": [i["src"] for i in images]
        })

    return final
