from django import forms
from .models import Short


class ShortUploadForm(forms.ModelForm):
    class Meta:
        model = Short
        fields = [
            "title",
            "description",
            "thumbnail",
            "video",
            "content_type",
        ]