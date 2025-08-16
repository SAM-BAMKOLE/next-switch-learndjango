from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import *
from django.contrib.auth import authenticate, get_user_model

User = get_user_model()
cssStyle = "w-full px-4 py-2 border border-gray-300 rounded-lg text-gray-700 focus:outline-none focus:ring focus:ring-green-100"


class RegisterForm(UserCreationForm):
    first_name = forms.CharField(
        widget=forms.TextInput(attrs={"class": cssStyle, "placeholder": "Firstname"})
    )
    last_name = forms.CharField(
        widget=forms.TextInput(attrs={"class": cssStyle, "placeholder": "Lastname"})
    )
    username = forms.CharField(
        widget=forms.TextInput(attrs={"class": cssStyle, "placeholder": "Username"})
    )
    email = forms.CharField(
        widget=forms.EmailInput(
            attrs={"class": cssStyle, "placeholder": "Email address"}
        )
    )
    password1 = forms.CharField(
        widget=forms.PasswordInput(
            attrs={"class": cssStyle, "placeholder": "Your password"}
        )
    )
    password2 = forms.CharField(
        widget=forms.PasswordInput(
            attrs={"class": cssStyle, "placeholder": "Confirm password"}
        )
    )
    usable_password = None

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ["first_name", "last_name", "username", "email"]

    def save(self, commit=True):
        user = super().save(commit=False)
        if commit:
            user.save()

        return user


class UserLoginForm(forms.Form):
    email = forms.CharField(
        widget=forms.TextInput(
            attrs={
                "class": cssStyle,
                "id": "email",
                "placeholder": "Enter your email address",
            }
        ),
        label="Email Address",
    )
    password = forms.CharField(
        widget=forms.PasswordInput(
            attrs={
                "class": cssStyle,
                "id": "password",
                "placeholder": "Enter your password",
            }
        ),
        label="Password",
    )

    def __init__(self, *args, **kwargs):
        self.request = kwargs.pop("request", None)
        super().__init__(*args, **kwargs)

    def clean(self, *args, **kwargs):
        email = self.cleaned_data.get("email")
        password = self.cleaned_data.get("password")

        if email and password:
            user = authenticate(request=self.request, email=email, password=password)
            print(user, email, password)
            if not user:
                raise forms.ValidationError("This user does not exist")
            if not user.check_password(password):
                raise forms.ValidationError("Incorrect credentials")
            if not user.is_active:
                raise forms.ValidationError("This user;s account is inactive")

            self.user = user
        return super(UserLoginForm, self).clean()
