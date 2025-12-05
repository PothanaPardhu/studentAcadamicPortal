from django import forms
from django.contrib.auth.models import User
from .models import Student

class UserRegistrationForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput(), min_length=6)
    password2 = forms.CharField(widget=forms.PasswordInput(), label='Confirm password', min_length=6)

    class Meta:
        model = User
        fields = ('username','first_name','last_name','email')

    def clean_password2(self):
        cd = self.cleaned_data
        if cd.get('password') != cd.get('password2'):
            raise forms.ValidationError("Passwords don't match")
        return cd.get('password2')

class StudentProfileForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ('reg_no','roll_no','branch')
