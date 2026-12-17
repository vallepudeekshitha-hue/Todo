from django import forms

from .models import Task


class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ["title", "description", "due_date"]
        widgets = {
            "title": forms.TextInput(
                attrs={
                    "class": "field-input",
                    "placeholder": "e.g. Plan the week",
                    "maxlength": "200",
                }
            ),
            "description": forms.Textarea(
                attrs={
                    "class": "field-input field-textarea",
                    "placeholder": "Add a few details (optional)",
                    "rows": "4",
                }
            ),
            "due_date": forms.DateInput(
                attrs={"class": "field-input", "type": "date"},
                format="%Y-%m-%d",
            ),
        }
