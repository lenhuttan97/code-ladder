from string import Template

from prompts import load

prompt = Template(load("classify", 2)).safe_substitute(shop="Nắng")  # quên labels
print(prompt.splitlines()[1])
