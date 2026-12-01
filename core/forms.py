from django import forms
from django.utils.translation import gettext_lazy as _

from .models import Inquiry


class InquiryForm(forms.ModelForm):
    class Meta:
        model = Inquiry
        fields = ["experience", "package", "name", "email", "phone", "date", "guests", "message"]
        widgets = {
            "date": forms.DateInput(attrs={"type": "date"}),
            "message": forms.Textarea(attrs={"rows": 4, "placeholder": _("Cuéntanos qué tienes en mente…")}),
            "experience": forms.HiddenInput(),
            "package": forms.HiddenInput(),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["experience"].required = False
        self.fields["package"].required = False
        self.fields["guests"].widget.attrs["min"] = 1
