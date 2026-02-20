import re
from django import forms
from .models import Lead

class RegistrationForm(forms.ModelForm):
    # Requirement: Sample of 3 countries [cite: 26]
    COUNTRY_CHOICES = [
        ('', 'Select Country'),
        ('UK', 'United Kingdom'),
        ('CY', 'Cyprus'),
        ('GR', 'Greece'),
    ]

    country = forms.ChoiceField(choices=COUNTRY_CHOICES)
    password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = Lead
        fields = ['first_name', 'last_name', 'email', 'country', 'country_code', 'phone_number', 'password']
        
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields:
            self.fields[field].widget.attrs.update({'class': 'form-control'})
        
        self.fields['country_code'].widget.attrs.update({'readonly': 'readonly'})

    def clean_first_name(self):
        data = self.cleaned_data.get('first_name')
        if len(data) <= 3:
            raise forms.ValidationError("First Name must be longer than 3 characters.") [cite: 19]
        return data

    def clean_last_name(self):
        data = self.cleaned_data.get('last_name')
        if len(data) <= 3:
            raise forms.ValidationError("Last Name must be longer than 3 characters.") [cite: 19]
        return data

    def clean_password(self):
        data = self.cleaned_data.get('password')
        if not re.search(r'[A-Z]', data):
            raise forms.ValidationError("Password must include at least 1 capital letter.") [cite: 19]
        if not re.search(r'[0-9]', data):
            raise forms.ValidationError("Password must include at least 1 number.") [cite: 19]
        if not re.search(r'[^a-zA-Z0-9]', data):
            raise forms.ValidationError("Password must include at least 1 symbol.") [cite: 19]
        return data