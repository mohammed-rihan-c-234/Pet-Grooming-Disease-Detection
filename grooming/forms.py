from django import forms

from .models import Appointment, Shop, User


class SignUpForm(forms.ModelForm):
    shop_name = forms.CharField(
        max_length=100,
        required=False,
        help_text="Required if registering as a Shop Owner",
    )
    password = forms.CharField(widget=forms.PasswordInput)
    first_name = forms.CharField(required=True)
    last_name = forms.CharField(required=True)
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ("first_name", "last_name", "username", "email", "role")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            existing = field.widget.attrs.get("class", "")
            field.widget.attrs["class"] = (existing + " form-control").strip()
            if field.required:
                field.widget.attrs["required"] = "required"

    def clean_username(self):
        username = (self.cleaned_data.get("username") or "").strip()
        if not username.isalnum():
            raise forms.ValidationError("Username must be alphanumeric (letters and digits only).")
        return username

    def clean(self):
        cleaned = super().clean()
        role = cleaned.get("role")
        shop_name = (cleaned.get("shop_name") or "").strip()
        if role == "owner" and not shop_name:
            self.add_error("shop_name", "Shop name is required for Shop Owner accounts.")
        return cleaned

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data["password"])
        if commit:
            user.save()
        return user


class BookingForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = ["owner_name", "pet_name", "pet_type", "breed", "services", "date", "time", "notes"]
        widgets = {
            "date": forms.DateInput(attrs={"type": "date"}),
            "time": forms.TimeInput(attrs={"type": "time"}),
            "services": forms.CheckboxSelectMultiple(),
        }


class ShopForm(forms.ModelForm):
    class Meta:
        model = Shop
        fields = ["name", "address", "description", "distance", "image_url"]
