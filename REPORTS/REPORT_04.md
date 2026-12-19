# Отчёт по практической работе 4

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
| A | да | Создано приложение `blog`, добавлено в `INSTALLED_APPS`; модель `Post` с полями `title`, `slug`, `content`, `is_published`, `created_at`, `updated_at`; выполнены `makemigrations` и `migrate`, миграция `0001_initial` применена |
| B | да | Создан суперпользователь, вход в `/admin/` работает; `Post` зарегистрирован в `admin.py` с `list_display`, `list_filter`, `search_fields`, `prepopulated_fields` |
| C | да | В админке 3 записи, из них 1 с `is_published=False` (черновик) |
| D | да | Реализованы `__str__` (возвращает `title`) и `class Meta` (`ordering`, `verbose_name`, `verbose_name_plural`) |
| E | да | Отчёт заполнен |

## 4. Ответы на вопросы

**Модель и поле модели.** Модель — Python-класс (наследник `django.db.models.Model`), описывающий таблицу БД: каждый атрибут-поле соответствует столбцу. Поле — тип данных столбца и его ограничения (`CharField`, `TextField`, `BooleanField`, `DateTimeField`, `SlugField` и др.).

**ORM и зачем он нужен.** ORM (Object-Relational Mapping) — слой Django, связывающий классы Python с таблицами БД. Вместо ручного SQL (`INSERT`, `SELECT`) работаем с объектами и QuerySet (`Post.objects.create(...)`, `Post.objects.filter(...)`); ORM сам генерирует и выполняет SQL.

**`makemigrations` vs `migrate`.** `makemigrations` сравнивает модели с последними миграциями и создаёт новые файлы миграций (описание изменения схемы). `migrate` применяет эти файлы к БД (создаёт/меняет таблицы).

**Суперпользователь и админ-панель.** Суперпользователь — учётная запись с полными правами (создаётся `createsuperuser`). Админ-панель (`/admin/`) — встроенный интерфейс CRUD по зарегистрированным моделям для staff-пользователей.

**Зачем `__str__` и `slug` с `unique=True`.** `__str__` задаёт строковое представление объекта (используется в админке, shell, логах): без него в списках будет `Post object (1)`. `slug` с `unique=True` гарантирует уникальность URL-фрагмента в БД, чтобы две записи не имели одинаковый slug (понадобится для `/posts/<slug>/` на практике 5).

## 5. Структура проекта (фрагмент)

```text
django-course/
├── manage.py
├── requirements.txt
├── db.sqlite3
├── course_project/
│   ├── settings.py        # "blog" в INSTALLED_APPS
│   └── urls.py
├── pages/
├── blog/
│   ├── models.py          # class Post
│   ├── admin.py           # PostAdmin
│   ├── migrations/
│   │   └── 0001_initial.py
│   └── ...
├── static/
├── screenshots/
│   ├── practicum_01/
│   ├── practicum_02/
│   ├── practicum_03/
│   └── practicum_04/
│       ├── 01_admin_list.png
│       ├── 02_admin_edit.png
│       ├── 03_showmigrations.png
│       └── 04_shell.png
└── REPORTS/
    ├── REPORT_01.md
    ├── REPORT_02.md
    ├── REPORT_03.md
    └── REPORT_04.md
```

## 6. Скриншоты

1. Список записей в админке (`/admin/blog/post/`) — `screenshots/practicum_04/01_admin_list.png` (задания B, C)
2. Форма редактирования записи — `screenshots/practicum_04/02_admin_edit.png` (задание B)
3. Вывод `python manage.py showmigrations blog` — `screenshots/practicum_04/03_showmigrations.png` (задание A)
4. Вывод `Post.objects.count()` и `filter(is_published=True).count()` в shell — `screenshots/practicum_04/04_shell.png` (задание E)