import json

with open("file.json", "r", encoding= "utf-8")as f:
    data = json.load(f)

    print(data)
    print(type(data))

data = {
    "name": "Ayo",
    "age": 17,
    "is_student": False,
    "skills": ["python", "javascript"],
}

with open("user.json", "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2)