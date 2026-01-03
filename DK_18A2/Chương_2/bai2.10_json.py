import json

data = {
    "company": "Công ty TNHH Đất Việt",
    "address": "abc Giải Phóng – Hà Nội",
    "employees": [
        {"name": "A", "unit": "A1"},
        {"name": "B", "unit": "A2"},
        {"name": "C", "unit": "A1"},
        {"name": "D", "unit": "A3"}
    ]
}

total = len(data["employees"])
units = {}

for e in data["employees"]:
    units[e["unit"]] = units.get(e["unit"], 0) + 1

print("Tên công ty:", data["company"])
print("Địa chỉ:", data["address"])
print("Tổng số nhân viên:", total)

for u, c in units.items():
    print(f"Đơn vị {u}: {c} nhân viên – {c/total*100:.2f}%")
