from django.http import HttpResponse
from django.urls import reverse


def index(request):
    about_url = reverse("about")
    info_url = reverse("info_page", kwargs={"page_id": 2})

    html = f"""
    <h1>Главная</h1>
    <p>Курс: Технологии разработки веб-приложений на Django.</p>
    <p><a href="{about_url}">О проекте</a> (ссылка через reverse)</p>
    <p><a href="{info_url}">Инфо #2</a> (reverse + kwargs)</p>
    <ul>
        <li><a href="/">Главная</a></li>
        <li><a href="/about/">О проекте</a></li>
        <li><a href="/contacts/">Контакты</a></li>
        <li><a href="/info/1/">Инфо #1</a></li>
    </ul>
    """
    return HttpResponse(html)


def about(request):
    html = """
    <h1>О проекте</h1>
    <p><strong>ФИО:</strong> Федосеев Всеволод Сергеевич</p>
    <p><strong>Группа:</strong> 15.07В-ПИ2у/25б</p>
    <p>Учебный проект по Django. Практика 2: маршрутизация и views.</p>
    <p><a href="/">На главную</a></p>
    """
    return HttpResponse(html)


def contacts(request):
    html = """
    <h1>Контакты</h1>
    <p>Email: student@example.edu</p>
    <p>Telegram: @student_example</p>
    <p><a href="/">На главную</a></p>
    """
    return HttpResponse(html)


def info_page(request, page_id):
    html = f"""
    <h1>Информационная страница #{page_id}</h1>
    <p>Параметр <code>page_id={page_id}</code>.</p>
    <p><a href="/">На главную</a></p>
    """
    return HttpResponse(html)