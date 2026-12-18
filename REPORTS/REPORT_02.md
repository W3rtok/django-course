# Отчёт по практической работе 2

## 1. Студент

- **ФИО:** Федосеев Всеволод Сергеевич
- **Группа:** 15.07В-ПИ2у/25б
- **Дата:** 18.12.2026

## 2. Окружение

- **ОС:** Windows
- **Python:** 3.12.9
- **Django:** 5.1.15
- Команда активации venv и запуска сервера:

```bash
venv\Scripts\activate.bat
python manage.py runserver
```

## 3. Выполнение заданий

| Задание | Сделано (да/нет) | Комментарий |
|---------|------------------|-------------|
| A | да | `python manage.py startapp pages`, приложение добавлено в `INSTALLED_APPS`, `manage.py check` без ошибок |
| B | да | Реализованы 4 FBV в `pages/views.py`: `index`, `about`, `contacts`, `info_page`; ответы через `HttpResponse` |
| C | да | Создан `pages/urls.py`, подключён через `include("pages.urls")` в `course_project/urls.py`; у всех `path` задан `name=`; старый маршрут `/about/` из практики 1 удалён |
| D | да | Маршрут `info/<int:page_id>/` работает для целых чисел; `/info/abc/` → 404 |
| E | да | На главной ссылки через `reverse("about")` и `reverse("info_page", kwargs={"page_id": 2})`; отчёт заполнен |

## 4. Ответы на вопросы

**Project vs App.** Проект — это конфигурация всего сайта (`settings.py`, корневой `urls.py`, WSGI/ASGI). Приложение — модуль функциональности (страницы, блог, каталог). Функциональность размещают в app, глобальные настройки — в project.

**`include()`.** Функция `include()` подключает `urlpatterns` приложения в корневую маршрутизацию. Это позволяет хранить маршруты приложения в его собственном `urls.py` и монтировать их в проект по нужному префиксу (в курсе — в корень: `path("", include("pages.urls"))`).

**`name=`.** Имя маршрута — логическое имя для `path`. По нему строят URL через `reverse()` и `{% url %}` в шаблонах, не зашивая путь строкой; при смене пути в `urls.py` все ссылки через имя остаются корректными.

**`request`.** Обязательный первый аргумент FBV — объект HTTP-запроса. Через него доступны метод (GET/POST), параметры, пользователь, сессия и другая информация о запросе.

**`reverse` (3–5 предложений).** `reverse` — функция Django, которая по имени маршрута (`name` из `path`) строит строку URL. Она нужна, чтобы не прописывать пути вручную: при изменении URL в `urls.py` ссылки через имя маршрута остаются корректными. Для маршрутов с параметрами в `reverse` передают `kwargs` (например, `page_id=2` для `info_page`). Жёсткая ссылка `<a href="/about/">` сломается при смене пути, а `reverse("about")` — нет.

**Чем ссылка через `reverse` отличается от `<a href="/about/">` (шаг 7).** Ссылка через `reverse` строится из имени маршрута, поэтому при смене пути в `urls.py` она автоматически ведёт на новый адрес. Жёсткая `<a href="/about/">` привязана к конкретной строке и сломается, если путь изменить. `reverse` также удобен для параметрических URL (`kwargs`), где строку вручную собирать рискованно. Проверено: при замене `"about/"` на `"o-proekte/"` ссылка на главной через `reverse("about")` повела на `/o-proekte/` без правок в `views.py`.

## 5. Таблица маршрутов

| URL | name | View | Назначение |
|-----|------|------|------------|
| `/` | `index` | `pages.views.index` | Главная |
| `/about/` | `about` | `pages.views.about` | О проекте |
| `/contacts/` | `contacts` | `pages.views.contacts` | Контакты |
| `/info/<int:page_id>/` | `info_page` | `pages.views.info_page` | Параметр URL |

## 6. Структура проекта

```text
django-course/
├── manage.py
├── requirements.txt
├── course_project/
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── pages/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── migrations/
│   │   └── __init__.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
├── screenshots/
│   ├── practicum_01/
│   │   ├── 01_venv_activate.png
│   │   ├── 02_django_install.png
│   │   ├── 03_django_version_requirements.png
│   │   ├── 04_start_page.png
│   │   ├── 05_about_page.png
│   │   └── 06_check.png
│   └── practicum_02/
│       ├── 01_index.png
│       ├── 02_about.png
│       ├── 03_contacts.png
│       ├── 04_info_1.png
│       ├── 05_info_404.png
│       └── 06_reverse_check.png
└── REPORTS/
    ├── REPORT_01.md
    └── REPORT_02.md
```

> `venv/` и `__pycache__/` в дереве не показаны.

## 7. Скриншоты

1. Главная страница `/` со ссылками через `reverse` — `screenshots/practicum_02/01_index.png` (задание B/E)
2. Страница `/about/` — `screenshots/practicum_02/02_about.png` (задание B)
3. Страница `/contacts/` — `screenshots/practicum_02/03_contacts.png` (задание B)
4. Страница `/info/1/` — `screenshots/practicum_02/04_info_1.png` (задание D)
5. `/info/abc/` → 404 — `screenshots/practicum_02/05_info_404.png` (задание D)
6. Демонстрация `reverse`: `/o-proekte/` после смены пути — `screenshots/practicum_02/06_reverse_check.png` (задание E)