import json

data = {"b": 2, "a": 1}
json_str = json.dumps(data, indent=4, sort_keys=True)
print(json_str)
