from django import forms
from .models import DiseaseCheck

class DiseaseCheckForm(forms.ModelForm):
    class Meta:
        model = DiseaseCheck
        fields = ['animal_type', 'image']
        widgets = {
            'animal_type': forms.Select(attrs={'class': 'form-control'}),
            'image': forms.FileInput(attrs={'class': 'form-control'}),
        }
