# Отчёт по практической работе 3

## 1. Студент

- **ФИО:** Федосеев Всеволод Сергеевич
- **Группа:** 15.07В-ПИ2у/25б
- **Дата:** 19.12.2026

## 2. Окружение

- **ОС:** Windows
- **Python:** 3.12.10
- **Django:** 5.1.15
- Команда активации venv и запуска сервера:

```bash
venv\Scripts\activate.bat
python manage.py runserver
```

## 3. Выполнение заданий

| Задание | Сделано (да/нет) | Комментарий |
|---------|------------------|-------------|
| A | да | Все 4 страницы (`index`, `about`, `contacts`, `info_page`) переведены на `render()`; шаблоны в `pages/templates/pages/`, есть `base.html` с шапкой, навигацией и подвалом |
| B | да | На главной `{% for %}` по `quick_links`; в `info_page.html` `{% if %}/{% elif %}/{% else %}` по `page_id`; данные из контекста (`student_name`, `group_name`, `email` и т.д.) |
| C | да | Дочерние шаблоны начинаются с `{% extends "pages/base.html" %}`; переопределены `content` и `title` |
| D | да | В меню только `{% url %}`; CSS подключён через `{% load static %}` + `{% static 'css/style.css' %}`; в `settings.py` задан `STATICFILES_DIRS`; `style.css` загружается со статусом 200 |
| E | да | Отчёт заполнен |

## 4. Ответы на вопросы

**Что такое шаблон и контекст.** Шаблон — HTML-файл с разметкой и конструкциями DTL (`{{ }}`, `{% %}`), отвечающий за представление. Контекст — словарь «имя → значение», который view передаёт шаблону; ключи доступны как переменные.

**Зачем `render()`.** `render(request, template_name, context)` находит шаблон, отрисовывает его с контекстом и возвращает `HttpResponse` с готовым HTML. Позволяет держать вёрстку отдельно от Python-кода.

**Что такое `{% extends %}` и `{% block %}`.** `{% extends %}` — наследование шаблона (первая строка дочернего). `{% block имя %}` — именованная область, которую дочерний шаблон переопределяет, не дублируя общий каркас.

**Чем шаблон отличается от статического файла.** Шаблон обрабатывается Django (DTL подставляет данные и генерирует HTML). Статический файл (CSS, JS, изображения) отдаётся браузеру как есть, без обработки.

**Чем `{% url %}` похож на `reverse()`.** Оба строят URL по имени маршрута (`name=` из `urls.py`): `reverse()` — в Python-коде, `{% url %}` — в шаблоне. При смене пути в `urls.py` ссылки не ломаются.

## 5. Структура проекта (фрагмент)

```text
django-course/
├── manage.py
├── requirements.txt
├── course_project/
│   ├── settings.py        # STATICFILES_DIRS = [BASE_DIR / "static"]
│   └── urls.py
├── pages/
│   ├── views.py           # render()
│   ├── urls.py
│   └── templates/
│       └── pages/
│           ├── base.html
│           ├── index.html
│           ├── about.html
│           ├── contacts.html
│           └── info_page.html
├── static/
│   └── css/
│       └── style.css
├── screenshots/
│   ├── practicum_01/
│   ├── practicum_02/
│   └── practicum_03/
│       ├── 01_index.png
│       ├── 02_about.png
│       ├── 03_contacts.png
│       ├── 04_info_1.png
│       ├── 05_info_2.png
│       └── 06_static_200.png
└── REPORTS/
    ├── REPORT_01.md
    ├── REPORT_02.md
    └── REPORT_03.md
```

## 6. Скриншоты

1. Главная `/` (шапка, меню, ссылки из `for`, подвал) — `screenshots/practicum_03/01_index.png` (задания A, B, C)
2. Страница `/about/` (ФИО, группа, контекст) — `screenshots/practicum_03/02_about.png` (задание B)
3. Страница `/contacts/` (стили) — `screenshots/practicum_03/03_contacts.png` (задание D)
4. Страница `/info/1/` — `screenshots/practicum_03/04_info_1.png` (задание B)
5. Страница `/info/2/` — `screenshots/practicum_03/05_info_2.png` (задание B)
6. DevTools → Network: `style.css` статус 200 — `screenshots/practicum_03/06_static_200.png` (задание D)