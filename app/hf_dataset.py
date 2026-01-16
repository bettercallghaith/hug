from datasets import Dataset, load_dataset

def push_to_hf(data, hf_token, domain):
    dataset_name = f"{domain}-products"

    try:
        existing = load_dataset(dataset_name, split="train", token=hf_token)
        existing_keys = set(zip(existing["domain"], existing["product_id"]))
        rows = existing.to_list()
    except:
        existing_keys = set()
        rows = []

    new_rows = []
    for row in data:
        key = (row["domain"], row["product_id"])
        if key not in existing_keys:
            new_rows.append(row)

    if not new_rows:
        return {"status": "no_new_products"}

    combined = rows + new_rows
    ds = Dataset.from_list(combined)
    ds.push_to_hub(dataset_name, token=hf_token)

    return {"status": "uploaded", "new": len(new_rows), "total": len(combined)}
