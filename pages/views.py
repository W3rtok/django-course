from django.shortcuts import render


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