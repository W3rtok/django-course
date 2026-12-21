# Отчёт по практической работе 6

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
| A | да | Создан `blog/forms.py` (`PostForm` с полями `title`, `content`); view `post_create` с ветками GET и POST |
| B | да | `slug` генерируется автоматически через `_unique_slug` (уникальность проверяется циклом); новые записи с формы сохраняются с `is_published=False` |
| C | да | В шаблоне `post_form.html` есть `{% csrf_token %}`; после успешного POST — `redirect("blog:post_list")` (PRG) |
| D | да | Ошибки полей отображаются в шаблоне (в т.ч. кастомная `clean_title` — «Заголовок должен быть не короче 5 символов»); блок `messages` подключён в `base.html` |
| E | да | Отчёт заполнен |

## 4. Ответы на вопросы

**Чем GET отличается от POST в формах.** GET передаёт параметры в строке URL (`?q=hello`) — используется для поиска, фильтров, пагинации. POST передаёт данные в теле запроса — используется для создания/изменения данных на сервере. На практике создание записи идёт только через POST.

**Что такое `ModelForm` и `is_valid()`.** `ModelForm` — форма, автоматически построенная по модели (`Meta.model`, `Meta.fields`); умеет `save()` в БД. `is_valid()` запускает валидаторы полей и `clean_*`/`clean()`; при `True` нормализованные значения доступны в `cleaned_data`, при `False` — ошибки в `form.errors`.

**Зачем `{% csrf_token %}`.** Защита от CSRF-атак: Django сверяет скрытый токен из формы с токеном в сессии. Без него POST отклоняется с ошибкой 403.

**Что такое POST → Redirect → GET.** После успешного POST сервер отвечает редиректом (302) на другую страницу, браузер делает GET. Это защищает от повторной отправки формы при обновлении страницы (F5).

**Почему новая запись не видна на `/posts/` до публикации в admin.** В `post_create` явно задаётся `post.is_published = False`, а `post_list` фильтрует `filter(is_published=True)`. Пока черновик не опубликован в админке — на публичном списке его нет.

## 5. Фрагмент кода `post_create`

```python
def post_create(request):
    if request.method == "POST":
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)       # объект в памяти
            post.slug = _unique_slug(post.title) # генерируем уникальный slug
            post.is_published = False            # черновик
            post.save()                          # сохраняем в БД
            messages.success(
                request,
                "Запись сохранена как черновик. После проверки её опубликуют в админке.",
            )
            return redirect("blog:post_list")    # PRG
    else:
        form = PostForm()                        # пустая форма для GET

    return render(
        request,
        "blog/post_form.html",
        {"form": form, "page_title": "Новая запись"},
    )
```

## 6. Скриншоты

1. Форма `/posts/create/` (пустая) — `screenshots/practicum_06/01_form.png` (задание A)
2. Ошибка валидации (короткий заголовок) — `screenshots/practicum_06/02_validation_errors.png` (задание D)
3. После Submit: `/posts/` + зелёное сообщение — `screenshots/practicum_06/03_success_message.png` (задания B, C, D)
4. Админка: новая запись как черновик (`is_published=False`) — `screenshots/practicum_06/04_admin_draft.png` (задание B)