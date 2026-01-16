from flask import Flask, request, jsonify
from detectors import detect_platform
from woocommerce import normalize as wc_normalize
from shopify import normalize as sh_normalize
from hf_dataset import push_to_hf

app = Flask(__name__)

@app.route("/scrape", methods=["POST"])
def scrape():
    body = request.json
    site = body.get("site")
    hf_token = body.get("hf_token")

    if not site or not hf_token:
        return jsonify({"error": "site and hf_token required"}), 400

    platform = detect_platform(site)

    if platform == "woocommerce":
        products = wc_normalize(site)
    elif platform == "shopify":
        products = sh_normalize(site)
    else:
        return jsonify({"error": "unsupported platform"}), 400

    domain = site.replace("https://", "").replace("http://", "")
    result = push_to_hf(products, hf_token, domain)

    return jsonify({
        "platform": platform,
        "domain": domain,
        "products_found": len(products),
        "huggingface": result
    })
