from django.contrib.auth import login
from django.shortcuts import redirect, render

from .forms import SignUpForm


def index(request):
    context = {
        "quick_links": [
            {"id": 1, "label": "Инфо #1"},
            {"id": 2, "label": "Инфо #2"},
            {"id": 3, "label": "Инфо #3"},
        ],
    }
    return render(request, "pages/index.html", context)


def about(request):
    context = {
        "student_name": "Федосеев Всеволод Сергеевич",
        "group_name": "15.07В-ПИ2у/25б",
        "description": (
            "Учебный проект по Django. "
            "На практике 3 HTML вынесен в шаблоны, оформление — в CSS."
        ),
    }
    return render(request, "pages/about.html", context)


def contacts(request):
    context = {
        "email": "student@example.edu",
        "telegram": "@student_example",
    }
    return render(request, "pages/contacts.html", context)


def info_page(request, page_id):
    context = {
        "page_id": page_id,
    }
    return render(request, "pages/info_page.html", context)


def signup(request):
    if request.user.is_authenticated:
        return redirect("blog:post_list")

    if request.method == "POST":
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("blog:post_list")
    else:
        form = SignUpForm()

    return render(request, "registration/signup.html", {"form": form})


def page_not_found(request, exception):
    return render(request, "404.html", status=404)

def server_error(request):
    return render(request, "500.html", status=500)