import requests

def detect_platform(site):
    try:
        r = requests.get(f"{site}/wp-json/", timeout=8)
        if r.status_code == 200:
            return "woocommerce"
    except:
        pass

    try:
        r = requests.get(f"{site}/products.json", timeout=8)
        if r.status_code == 200:
            return "shopify"
    except:
        pass

    return "unknown"
