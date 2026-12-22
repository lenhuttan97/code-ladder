from pydantic import BaseModel, ConfigDict


class Loose(BaseModel):
    quantity: int
    note: str | None


class Strict(BaseModel):
    model_config = ConfigDict(strict=True)
    quantity: int


print("text becomes a number:", Loose(quantity="3", note=None).quantity)
print("extra fields are dropped:", Loose(quantity=1, note=None, is_admin=True))
for label, action in (("| None is still required", lambda: Loose(quantity=1)), ("strict refuses text", lambda: Strict(quantity="3"))):
    try:
        action()
    except ValueError as error:
        print(f"{label}:", error.errors()[0]["type"])

item = Loose(quantity=1, note=None)
item.quantity = "abc"
print("assignment is not checked:", item.quantity)
