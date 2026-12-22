# module: the API
from decimal import Decimal

from fastapi import FastAPI

from models import BookingIn, BookingOut

app = FastAPI()


@app.post("/bookings", status_code=201)
def create_booking(booking: BookingIn) -> BookingOut:
    row = {"id": 1, "customer": booking.customer, "total": Decimal("90.50"), "internal_note": "khách khó tính"}
    return row
