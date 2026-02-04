from django import forms
from .models import Weight
from django.contrib.auth.forms import UserCreationForm

class WeightForm(forms.ModelForm):
    class Meta:
        model = Weight
        fields = ['weight']
        widgets = {
            'weight': forms.NumberInput(attrs={'class': 'input-box', 'placeholder': 'Enter weight in kg'})
        }
