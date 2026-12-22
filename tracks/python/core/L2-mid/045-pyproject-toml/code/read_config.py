import tomllib

with open("project/pyproject.toml", "rb") as file:
    config = tomllib.load(file)

print(config["project"]["name"], config["project"]["requires-python"])
print(config["project"]["scripts"])
print("tool sections:", sorted(config["tool"]))
