import json

data = {"name": "Nam", "age": 20}
json_str = json.dumps(data, ensure_ascii=False)
print(json_str)
