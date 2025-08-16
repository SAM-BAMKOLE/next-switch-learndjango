from django.shortcuts import render, redirect
from django.contrib.auth import get_user, login, logout
from .forms import *
from django.contrib.auth.models import AnonymousUser
from django.urls import reverse
from django.contrib.auth.decorators import login_required


# Create your views here.
def register_user(request):
    form = RegisterForm()
    user = get_user(request)

    if not isinstance(user, AnonymousUser):
        return redirect("index")

    context = {"form": form, "user": user}

    if request.method == "POST":
        form = RegisterForm(request.POST)

        if form.is_valid():
            user = form.save()
            return redirect("login")

        context["form"] = form

    return render(request, "auth/register.html", context)


def login_user(request):
    user = get_user(request)
    if user.is_authenticated:
        return redirect("index")

    next = request.GET.get("next")
    form = UserLoginForm(request.POST or None, request=request)

    if request.method == "POST":
        print("Before")
        if form.is_valid():
            print("After")
            user = form.user
            login(request, user)

            if next and next != request.path:
                return redirect(next)

            return redirect(reverse("index"))

    context = {"form": form}
    return render(request, "auth/login.html", context)


# @login_required
def logout_user(request):
    user = get_user(request)
    if isinstance(user, AnonymousUser):
        return redirect("login")

    if request.method == "POST":
        logout(request)
    return redirect("register")
