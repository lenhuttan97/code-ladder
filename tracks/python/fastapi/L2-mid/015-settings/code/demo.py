import os
import tempfile
from pathlib import Path

from pydantic import ValidationError

from settings import Settings

with tempfile.TemporaryDirectory() as folder:
    env_file = Path(folder) / ".env"
    env_file.write_text("SHOP_PAYMENT_URL=https://pay.example.com\nSHOP_PAYMENT_KEY=k3y\nSHOP_PAGE_SIZE=50\n")
    os.environ["SHOP_PAGE_SIZE"] = "10"
    os.environ["SHOP_ALLOWED_ORIGINS"] = '["https://shop.example.com"]'
    settings = Settings(_env_file=env_file)

print("environment beats .env:", settings.page_size, "| list:", settings.allowed_origins)
print("printed:", settings.payment_key, "| used:", settings.payment_key.get_secret_value() == "k3y")

os.environ |= {"SHOP_PAGE_SIZE": "many", "SHOP_ENVIRONMENT": "prod"}
try:
    Settings(_env_file=None)
except ValidationError as error:
    for problem in error.errors(include_input=False):
        print(".".join(map(str, problem["loc"])), "|", problem["msg"])
