from django import forms
from .models import Member
from django.contrib.auth.models import User


class RegistrationForm(forms.ModelForm):
    username = forms.CharField(max_length=150, required=False, help_text="Optional: create username")
    password = forms.CharField(widget=forms.PasswordInput, required=False, help_text="Optional: password for site login")

    class Meta:
        model = Member
        fields = ['full_name','email','age','gender','height_cm','weight_kg','activity_level','diet_preference','username','password']

    def save(self, commit=True):
        member = super().save(commit=False)
        username = self.cleaned_data.get('username')
        password = self.cleaned_data.get('password')
        if username:
            user = User.objects.create_user(username=username, email=self.cleaned_data.get('email'), password=password or None)
            member.user = user
        if commit:
            member.save()
        return member

