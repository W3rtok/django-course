# Отчёт по практической работе 5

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

## 3. Выполнение заданий

| Задание | Сделано (да/нет) | Комментарий |
|---------|------------------|-------------|
| A | да | `post_list`: `Post.objects.filter(is_published=True).order_by("-created_at")`; `post_detail`: `get_object_or_404(Post, slug=slug, is_published=True)` |
| B | да | Создан `blog/urls.py` с `app_name = "blog"`; подключён `path("posts/", include("blog.urls"))` в `course_project/urls.py`; в шаблонах `{% url 'blog:post_list' %}` и `{% url 'blog:post_detail' slug=post.slug %}`; в `base.html` добавлен пункт «Записи» |
| C | да | Шаблоны `blog/templates/blog/post_list.html` и `post_detail.html`, наследование `pages/base.html`; в списке `truncatewords:30` и `date:"d.m.Y H:i"`; в детали `linebreaks` |
| D | да | `Paginator(queryset, per_page=2)`, `page_obj`, ссылки «← Назад» / «Вперёд →», `?page=2` работает (4 страницы при 8 опубликованных) |
| E | да | Отчёт заполнен |

## 4. Ответы на вопросы

**QuerySet и когда он обращается к БД.** QuerySet — описание набора записей из таблицы. Он «ленивый»: запрос к БД выполняется только когда данные реально нужны (итерация в шаблоне, `list()`, `count()` и т.п.). Цепочка `filter().order_by()` уточняет запрос до выполнения.

**`filter` vs `get`.** `filter(условие)` возвращает QuerySet — 0 или больше записей. `get(условие)` возвращает ровно один объект; при 0 — исключение `DoesNotExist`, при >1 — `MultipleObjectsReturned`.

**Зачем `get_object_or_404`.** Сокращение: если `get` нашёл объект — вернуть его, если `DoesNotExist` — Django отвечает 404 (а не 500). Удобно для детальных страниц публичной части.

**Пагинация и `page_obj`.** Пагинация — разбиение длинного списка на страницы по `per_page`. `Paginator` знает общее число страниц; `page_obj` — записи текущей страницы с `has_previous`/`has_next`/`number` для навигации. Номер берётся из `request.GET.get("page")`.

**Зачем `app_name` и префикс `blog:`.** `app_name = "blog"` задаёт пространство имён URL, чтобы имена `post_list`/`post_detail` не пересекались с другими приложениями. В шаблонах используется `{% url 'blog:post_list' %}`.

## 5. Фрагменты кода

**`blog/views.py` — список:**

```python
def post_list(request):
    queryset = Post.objects.filter(is_published=True).order_by("-created_at")
    paginator = Paginator(queryset, per_page=2)
    page_number = request.GET.get("page", 1)
    try:
        page_obj = paginator.page(page_number)
    except PageNotAnInteger:
        page_obj = paginator.page(1)
    except EmptyPage:
        page_obj = paginator.page(paginator.num_pages)
    return render(request, "blog/post_list.html", {
        "page_obj": page_obj,
        "page_title": "Все записи",
    })
```

**`blog/views.py` — деталь:**

```python
def post_detail(request, slug):
    post = get_object_or_404(Post, slug=slug, is_published=True)
    return render(request, "blog/post_detail.html", {"post": post})
```

## 6. Проверка в shell

```text
>>> Post.objects.filter(is_published=True).count()
8
>>> Post.objects.filter(is_published=False).count()
1
```

Всего 9 записей: 8 опубликованных, 1 черновик (`is_published=False`). При `per_page=2` — 4 страницы пагинации.

## 7. Скриншоты

1. Список `/posts/` — первая страница с пагинацией — `screenshots/practicum_05/01_list_page1.png` (задания A, D)
2. Список `/posts/?page=2` — вторая страница — `screenshots/practicum_05/02_list_page2.png` (задание D)
3. Детальная страница `/posts/chernovik-lektsii/` — `screenshots/practicum_05/03_detail.png` (задание C)
4. `/posts/123/` → 404 — `screenshots/practicum_05/04_404_bad_slug.png` (задание A)
5. Проверка в shell (`filter(is_published=True).count()` → 8, `filter(is_published=False).count()` → 1) — `screenshots/practicum_05/05_shell_counts.png` (задание E)