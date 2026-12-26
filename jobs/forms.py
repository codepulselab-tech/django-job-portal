from django import forms

from .models import Application, Job


class JobForm(forms.ModelForm):
    class Meta:
        model = Job
        fields = ["title", "company", "location", "job_type", "tag", "description"]
        widgets = {
            "description": forms.Textarea(attrs={"rows": 8}),
        }


class ApplicationForm(forms.ModelForm):
    class Meta:
        model = Application
        fields = ["name", "email", "note"]
        widgets = {
            "note": forms.Textarea(attrs={"rows": 5}),
        }