# Django Course Project

Учебный блог на Django. Проект по дисциплине «Технологии разработки веб-приложений на Django».

- **Автор:** Федосеев Всеволод Сергеевич
- **Группа:** 15.07В-ПИ2у/25б

## Описание

Учебный сайт-блог: статические страницы (`pages`), публичный список записей с пагинацией, детальная страница по slug, создание черновиков через форму на сайте, регистрация/вход, страница «Мои записи», редактирование своих записей, админка Django для управления записями и публикации.

## Стек

- Python 3.12
- Django 5.1.15
- SQLite

## Установка и запуск

```bash
python -m venv venv
venv\Scripts\activate.bat
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Открыть: <http://127.0.0.1:8000/>

## Приложения

- `pages` — статические страницы (`/`, `/about/`, `/contacts/`, `/info/<id>/`), регистрация (`signup`), шаблоны `base.html`, `404.html`, `registration/`.
- `blog` — модель `Post`, публичный список (`/posts/`), деталь (`/posts/<slug>/`), форма создания (`/posts/create/`), «Мои записи» (`/posts/my/`), редактирование (`/posts/<pk>/edit/`).

## Реализованные возможности

- Практика 1: проект, venv, первая view.
- Практика 2: приложение `pages`, `include`, `reverse`, именованные маршруты.
- Практика 3: шаблоны (`base.html`, DTL), `render`, static (CSS).
- Практика 4: модель `Post`, миграции, админка, суперпользователь.
- Практика 5: ORM, список/деталь, `get_object_or_404`, `Paginator`, 404.
- Практика 6: `ModelForm`, `POST`, CSRF, черновики с сайта, `messages`, PRG.
- Практика 7: `User`, регистрация/вход/выход, `@login_required`, поле `author`, «Мои записи», редактирование только своих записей.
- Практика 8: кастомная `404.html` + `handler404`, `STATIC_ROOT` + `collectstatic`, README, план деплоя.

## Деплой (план)

Для публикации выбрал бы **PaaS** (например, Railway или Render) — меньше ручной настройки, есть бесплатный tier.

Шаги:

1. В `settings.py` на хостинге задать переменные окружения:
   - `DJANGO_DEBUG=False`
   - `DJANGO_SECRET_KEY` — уникальный ключ (не хранить в git)
   - `DJANGO_ALLOWED_HOSTS=имя-хоста.на-платформе`
2. `python manage.py migrate` на сервере.
3. `python manage.py collectstatic` — статику раздаёт WhiteNoise (подключить) или Nginx.
4. Запуск через Gunicorn (WSGI: `course_project.wsgi:application`) — на PaaS прописывается в команде старта; на VPS — Nginx + Gunicorn + systemd.
5. База: для учебного проекта SQLite; на реальном — PostgreSQL через переменную `DATABASE_URL`.

Секреты (`SECRET_KEY`, пароли БД) в репозиторий не коммитятся; `.env`/переменные окружения — на стороне хостинга.

## Скриншоты

- `screenshots/practicum_01/` … `screenshots/practicum_08/`

## Отчёты

- `REPORTS/REPORT_01.md` … `REPORTS/REPORT_08.md`