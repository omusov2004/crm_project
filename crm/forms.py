from django import forms
from .models import Contact, Deal


class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = ["name", "email", "phone", "company", "status"]


class DealForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        user = kwargs.pop("user", None)
        super().__init__(*args, **kwargs)

        if user:
            self.fields["contact"].queryset = user.contacts.all()

    class Meta:
        model = Deal
        fields = ["contact", "title", "value", "stage", "expected_close_date"]
