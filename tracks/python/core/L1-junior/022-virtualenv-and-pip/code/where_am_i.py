import sys

in_venv = sys.prefix != sys.base_prefix
print("Trong môi trường ảo:", in_venv)
