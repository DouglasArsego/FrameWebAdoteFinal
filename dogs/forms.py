from django import forms
from .models import Dog

class DogForm(forms.ModelForm):
    class Meta:
        model = Dog
        fields = ['name', 'breed', 'age', 'gender', 'size', 'image', 'image_url', 'description', 'temperament', 'vaccinated', 'neutered']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control rounded-3 border py-2 shadow-none', 
                'placeholder': 'Ex: Rex, Pipoca...'
            }),
            'breed': forms.TextInput(attrs={
                'class': 'form-control rounded-3 border py-2 shadow-none', 
                'placeholder': 'Ex: Poodle, SRD (Vira-lata)...'
            }),
            'age': forms.TextInput(attrs={
                'class': 'form-control rounded-3 border py-2 shadow-none', 
                'placeholder': 'Ex: 2 anos, 6 meses...'
            }),
            'gender': forms.Select(attrs={
                'class': 'form-select rounded-3 border py-2 shadow-none'
            }),
            'size': forms.Select(attrs={
                'class': 'form-select rounded-3 border py-2 shadow-none'
            }),
            'image': forms.FileInput(attrs={
                'class': 'form-control rounded-3 border py-1 shadow-none'
            }),
            'image_url': forms.URLInput(attrs={
                'class': 'form-control rounded-3 border py-2 shadow-none', 
                'placeholder': 'Ex: https://link-da-foto.com/foto.jpg'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control rounded-3 border py-2 shadow-none', 
                'rows': 3, 
                'placeholder': 'Conte sobre a personalidade, história e hábitos do cachorro...'
            }),
            'temperament': forms.TextInput(attrs={
                'class': 'form-control rounded-3 border py-2 shadow-none', 
                'placeholder': 'Ex: Brincalhão, Dócil, Inteligente...'
            }),
            'vaccinated': forms.CheckboxInput(attrs={
                'class': 'form-check-input shadow-none cursor-pointer', 
                'role': 'switch'
            }),
            'neutered': forms.CheckboxInput(attrs={
                'class': 'form-check-input shadow-none cursor-pointer', 
                'role': 'switch'
            }),
        }
