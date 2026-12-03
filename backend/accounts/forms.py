"""
Forms for account registration, login, and profile editing.
"""

from __future__ import annotations

from django import forms

ROLE_CHOICES = [
    ("patient", "Patient"),
    ("doctor", "Doctor"),
    ("receptionist", "Receptionist"),
    ("health_camp_coordinator", "Health Camp Coordinator"),
    ("admin", "Admin"),
]


class RegisterForm(forms.Form):
    username = forms.CharField(max_length=150, min_length=3, required=True,
                               widget=forms.TextInput(attrs={"class": "form-control", "placeholder": "Username"}))
    first_name = forms.CharField(max_length=150, required=True,
                                 widget=forms.TextInput(attrs={"class": "form-control", "placeholder": "First Name"}))
    last_name = forms.CharField(max_length=150, required=True,
                                widget=forms.TextInput(attrs={"class": "form-control", "placeholder": "Last Name"}))
    email = forms.EmailField(required=True,
                             widget=forms.EmailInput(attrs={"class": "form-control", "placeholder": "Email"}))
    phone = forms.CharField(max_length=20, required=False,
                            widget=forms.TextInput(attrs={"class": "form-control", "placeholder": "Phone (optional)"}))
    role = forms.ChoiceField(choices=ROLE_CHOICES, required=True,
                             widget=forms.Select(attrs={"class": "form-select"}))
    password1 = forms.CharField(widget=forms.PasswordInput(attrs={"class": "form-control", "placeholder": "Password"}))
    password2 = forms.CharField(widget=forms.PasswordInput(attrs={"class": "form-control", "placeholder": "Confirm Password"}))

    def clean_password2(self):
        p1 = self.cleaned_data.get("password1")
        p2 = self.cleaned_data.get("password2")
        if p1 and p2 and p1 != p2:
            raise forms.ValidationError("Passwords do not match.")
        return p2


class LoginForm(forms.Form):
    email = forms.EmailField(required=True,
                             widget=forms.EmailInput(attrs={"class": "form-control", "placeholder": "Email"}))
    password = forms.CharField(widget=forms.PasswordInput(attrs={"class": "form-control", "placeholder": "Password"}))
    next = forms.CharField(required=False, widget=forms.HiddenInput())


class ProfileForm(forms.Form):
    first_name = forms.CharField(max_length=150, required=True,
                                 widget=forms.TextInput(attrs={"class": "form-control"}))
    last_name = forms.CharField(max_length=150, required=True,
                                widget=forms.TextInput(attrs={"class": "form-control"}))
    phone = forms.CharField(max_length=20, required=False,
                            widget=forms.TextInput(attrs={"class": "form-control"}))
    new_password = forms.CharField(required=False, widget=forms.PasswordInput(attrs={"class": "form-control", "placeholder": "New Password (optional)"}))
