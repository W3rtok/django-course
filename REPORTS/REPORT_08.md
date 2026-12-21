# Отчёт по практической работе 8

## 1. Студент

- **ФИО:** Федосеев Всеволод Сергеевич
- **Группа:** 15.07В-ПИ2у/25б
- **Дата:** 21.12.2026

## 2. Окружение

- **ОС:** Windows
- **Python:** 3.12.10
- **Django:** 5.1.15
- Команда активации venv и запуска сервера:

```bash
venv\Scripts\activate.bat
python manage.py runserver
```

## 3. Чек-лист качества (шаг 1)

- [x] Единый `base.html`, CSS подключён на всех страницах.
- [x] `messages` отображаются после форм (практика 6).
- [x] Навигация: главная, записи, вход/регистрация или профиль/выход.
- [x] Нет traceback при обычных действиях (`check`, типовые URL).
- [x] В админке есть суперпользователь; минимум 3 поста для демо.
- [x] `requirements.txt` актуален: `pip freeze > requirements.txt` (`Django==5.1.15`, `asgiref==3.14.0`, `sqlparse==0.6.1`, `tzdata==2026.6`).

## 4. Выполнение заданий

| Задание | Сделано (да/нет) | Комментарий |
|---------|------------------|-------------|
| A | да | Пройден сквозной сценарий; создан `README.md` (описание, установка, приложения, возможности, план деплоя); `.gitignore` дополнен `staticfiles/`; `requirements.txt` актуален |
| B | да | Создан `pages/templates/404.html`; view `page_not_found(request, exception)` возвращает `render(..., status=404)`; в `course_project/urls.py` задан `handler404 = "pages.views.page_not_found"`; проверено при `DEBUG=False` + `ALLOWED_HOSTS=["127.0.0.1","localhost"]` |
| C | да | В `settings.py` задан `STATIC_ROOT = BASE_DIR / "staticfiles"`; `python manage.py collectstatic --noinput` — 128 файлов скопировано; `staticfiles/css/style.css` на месте |
| D | да | В `README.md` — план деплоя (PaaS: Railway/Render; env vars `DJANGO_DEBUG`, `DJANGO_SECRET_KEY`, `DJANGO_ALLOWED_HOSTS`; `migrate`, `collectstatic`, Gunicorn/WhiteNoise) |
| E | да | Отчёт заполнен; чек-лист, ответы по терминам, схема MVT, дата прогона `ACCEPTANCE.md` |

## 5. Ответы на термины (§ 2)

**`DEBUG`.** Булев флаг в `settings.py`. `True` — подробные страницы ошибок с traceback, упрощённая статика; `False` — общие страницы 404/500, нужны `ALLOWED_HOSTS`, `collectstatic`, логи.

**`ALLOWED_HOSTS`.** Список доменов/IP, с которых Django принимает запросы (защита от подмены Host). При `DEBUG=False` не может быть пустым.

**`SECRET_KEY`.** Секретная строка для подписи сессий/CSRF. В prod — уникальный, из переменной окружения, не в git.

**`STATICFILES_DIRS` vs `STATIC_ROOT`.** `STATICFILES_DIRS` — откуда собирать статику в dev (папка `static/`); `STATIC_ROOT` — куда `collectstatic` копирует всё для prod (у нас `staticfiles/`).

**404 vs 500.** 404 — ресурс не найден (нет URL или `get_object_or_404` не нашёл объект); 500 — необработанное исключение во view (при `DEBUG=False` без traceback).

**WSGI.** Интерфейс между веб-сервером и Django-приложением; точка входа — `course_project/wsgi.py` (для Gunicorn и др.).

## 6. Схема MVT для сценария «создание черновика»

```text
Браузер → GET /posts/create/
  → URLconf (course_project/urls.py → blog/urls.py: post_create)
  → View blog.views.post_create (GET): PostForm() → render("blog/post_form.html")
  → Template post_form.html (extends base.html) → HTML с формой + csrf_token

Браузер → POST /posts/create/ (title, content, csrf_token)
  → URLconf → View post_create (POST):
       PostForm(request.POST).is_valid()
       form.save(commit=False)
       post.slug = _unique_slug(post.title)
       post.is_published = False
       post.author = request.user
       post.save()            → Model Post → таблица blog_post в SQLite (ORM)
       messages.success(...)
       redirect("blog:my_posts")  → 302
  → Браузер: GET /posts/my/ → View my_posts → Template my_posts.html (запись как «Черновик»)
```

## 7. План деплоя

Выбран **PaaS** (Railway/Render) — меньше ручной настройки, есть бесплатный tier.

1. В `settings.py` на хостинге задать переменные окружения: `DJANGO_DEBUG=False`, `DJANGO_SECRET_KEY` (уникальный, не в git), `DJANGO_ALLOWED_HOSTS=имя-хоста`.
2. `python manage.py migrate` на сервере.
3. `python manage.py collectstatic`; статику раздаёт WhiteNoise (подключить) или Nginx.
4. Запуск через Gunicorn (`course_project.wsgi:application`) — команда старта на PaaS; на VPS — Nginx + Gunicorn + systemd.
5. БД: для учебного проекта SQLite; на реальном — PostgreSQL через переменную `DATABASE_URL`.

Секреты в репозиторий не коммитятся.

## 8. Прогон ACCEPTANCE.md

**Дата прогона:** 21.12.2026.

Пройдены шаги 1–12: главная, `/posts/` (только опубликованные), деталь по slug, 404 на несуществующий slug, 404 на черновик, регистрация/вход, создание черновика (redirect + сообщение, не виден в списке), «Мои записи», 404 на чужой edit, публикация в admin → появился на `/posts/`, logout, кастомная 404 при `DEBUG=False`.

**Замечания:** при `DEBUG=False` `runserver` не раздаёт статику — это ожидаемо, в prod её отдаёт Nginx/WhiteNoise (см. план деплоя). Функциональность при этом работает.

## 9. Скриншоты

1. Кастомная 404 при `DEBUG=False` — `screenshots/practicum_08/01_custom_404.png` (задание B)
2. `collectstatic` — 128 файлов — `screenshots/practicum_08/02_collectstatic.png` (задание C)
3. `dir staticfiles\css` — `style.css` — `screenshots/practicum_08/03_staticfiles_css.png` (задание C)
4. «Мои записи» (демо) — `screenshots/practicum_08/04_demo_my_posts.png` (демо)
5. Главная (демо) — `screenshots/practicum_08/05_demo_index.png` (демо)