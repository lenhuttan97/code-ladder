def parse_requirement(line):
    if "==" not in line:
        return (line.strip(), None)
    name, version = line.strip().split("==")
    return (name, version)


print(parse_requirement("httpx==0.29.0"))
print(parse_requirement("rich"))
