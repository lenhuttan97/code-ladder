from django import forms

from events.models import Event


class ContactForm(forms.Form):
    email = forms.EmailField(label="Email")
    message = forms.CharField(label="Lời nhắn", min_length=10, widget=forms.Textarea)

    def clean_email(self) -> str:
        return self.cleaned_data["email"].lower()


class EventForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = ["name", "starts_on", "ends_on", "seats"]
        widgets = {name: forms.DateInput(attrs={"type": "date"}) for name in ("starts_on", "ends_on")}

    def clean(self) -> dict[str, object]:
        data = super().clean()
        starts_on, ends_on = data.get("starts_on"), data.get("ends_on")
        if starts_on and ends_on and ends_on < starts_on:
            self.add_error("ends_on", "Ngày kết thúc phải sau ngày bắt đầu.")
        return data
