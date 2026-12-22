from pydantic import ValidationError

from models import BookingIn

GOOD = {
    "customer": "  lê lan ",
    "address": {"street": "12 Lê Lợi", "city": "Huế"},
    "items": [{"sku": "TEA-001", "quantity": "2"}],
    "start": "2026-03-01",
    "end": "2026-03-02",
}

booking = BookingIn.model_validate(GOOD)
print(repr(booking.customer), booking.items[0].quantity, booking.start.year)

bad = GOOD | {"customer": "Lan 2", "items": [{"sku": "tea", "quantity": 0}], "vip": True}
try:
    BookingIn.model_validate(bad)
except ValidationError as error:
    for problem in error.errors():
        print(".".join(map(str, problem["loc"])), "|", problem["type"], "|", problem["msg"])

try:
    BookingIn.model_validate(GOOD | {"end": "2026-02-01"})
except ValidationError as error:
    print(error.errors()[0]["loc"], error.errors()[0]["msg"])
