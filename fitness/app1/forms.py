from django import forms
from .models import Signup

class SignupForm(forms.ModelForm):
    class Meta:
        model = Signup
        fields = ['email', 'full_name']
        
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={
            'class': 'form-input',
            'placeholder': 'address@email.com'
        })
    )
    
    full_name = forms.CharField(
        widget=forms.TextInput(attrs={
            'class': 'form-input', 
            'placeholder': 'John Smith'
        })
    )

    


# class SignupForm(forms.Form):
#     email = forms.EmailField(required=True)
#     full_name = forms.CharField(max_length=150, required=True)






