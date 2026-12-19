import json
import pathlib

data=pathlib.Path("/Users/aman/Developer/personal/AI Engineering Course-GetSdeReady/_shared/tiffinbox/orders.json")

# //if it's a string we use json.loads() and if its a file we use json.load()

with open(data) as f:
    orders=json.load(f)
    print(json.dumps(orders, indent=2,sort_keys=True))