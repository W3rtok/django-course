# Отчёт по практической работе 1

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
| A | да | Создан venv, установлен Django 5.1.15, `requirements.txt` сохранён (`asgiref==3.14.0`, `Django==5.1.15`, `sqlparse==0.6.1`, `tzdata==2026.6`) |
| B | да | Проект `course_project` создан, сервер запущен, стартовая страница Django открывается |
| C | да | Реализована FBV `about` в `course_project/views.py` с `HttpResponse` (ФИО, группа, текст про Django); маршрут `/about/` подключён в `course_project/urls.py` |
| D | да | `python manage.py check` — `System check identified no issues (0 silenced).` |

## 4. Ответы на вопросы

**Задание E. Чем view отличается от template (2–4 предложения)?**

1. **View** — это функция (или класс) на Python, которая обрабатывает HTTP-запрос и формирует ответ: принимает `request`, выполняет логику и возвращает `HttpResponse` или результат `render()`. **Template** — это HTML-файл с разметкой и конструкциями DTL (`{{ }}`, `{% %}`), который отвечает только за представление данных. View решает, *что* показать и *какие* данные передать, а template — *как* это выглядит. На практике 1 template ещё не используется: view возвращает готовый HTML через `HttpResponse`.

## 5. Скриншоты

1. Создание venv, активация, обновление pip — `screenshots/practicum_01/01_venv_activate.png` (задание A)
2. Установка Django 5.1.15 — `screenshots/practicum_01/02_django_install.png` (задание A)
3. Версия Django и `requirements.txt` — `screenshots/practicum_01/03_django_version_requirements.png` (задание A)
4. Стартовая страница Django `http://127.0.0.1:8000/` — `screenshots/practicum_01/04_start_page.png` (задание B)
5. Страница `/about/` с ФИО и группой — `screenshots/practicum_01/05_about_page.png` (задание C)
6. Вывод `python manage.py check` — `screenshots/practicum_01/06_check.png` (задание D)
