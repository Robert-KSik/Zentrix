from django import forms

from .models import ContactMessage


class ContactForm(forms.ModelForm):
    """Django builds the HTML inputs AND the validation from the model."""

    class Meta:
        model = ContactMessage
        fields = ["name", "email", "topic", "message"]
        widgets = {"message": forms.Textarea(attrs={"rows": 6, "maxlength": 500})}

    def clean_name(self):
        name = self.cleaned_data["name"].strip()
        if len(name) < 2:
            raise forms.ValidationError("Please enter your name.")
        return name

    def clean_message(self):
        message = self.cleaned_data["message"].strip()
        if len(message) < 10:
            raise forms.ValidationError("Message should be at least 10 characters.")
        return message
