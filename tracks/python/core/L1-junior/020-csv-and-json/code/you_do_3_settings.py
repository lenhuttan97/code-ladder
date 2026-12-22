import json


def load_settings(path):
    try:
        with open(path, encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return {"theme": "light"}


print(load_settings("settings.json")["theme"])
with open("settings.json", "w", encoding="utf-8") as file:
    json.dump({"theme": "dark"}, file)
print(load_settings("settings.json")["theme"])
