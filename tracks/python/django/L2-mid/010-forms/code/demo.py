import setup_demo  # noqa: F401

from events.forms import ContactForm, EventForm

good = ContactForm({"email": "Lan@Example.com", "message": "Cho tôi hỏi giá vé"})
print(good.is_valid(), good.cleaned_data["email"])

bad = ContactForm({"email": "lan", "message": "hi"})
print(bad.is_valid())
for field, errors in bad.errors.items():
    print(f"  {field}: {errors[0]}")

event = EventForm({"name": "Hội sách", "starts_on": "2026-03-10", "ends_on": "2026-03-01", "seats": "-1", "is_featured": "on"})
print(event.is_valid(), dict(event.errors.items()))

event = EventForm({"name": "Hội sách", "starts_on": "2026-03-10", "ends_on": "2026-03-12", "seats": "50", "is_featured": "on"})
saved = event.save()
print("saved:", saved.pk, saved.seats, "featured:", saved.is_featured)
print(EventForm(instance=saved)["seats"].value(), "<b>" in str(ContactForm({"email": "<b>"})))
