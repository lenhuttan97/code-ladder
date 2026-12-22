import tomllib

with open("sample_pyproject.toml", "rb") as file:
    project = tomllib.load(file)["project"]
print(project["name"])
print(len(project["dependencies"]))
