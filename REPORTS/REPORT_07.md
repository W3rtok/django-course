# Отчёт по практической работе 7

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
| A | да | В модель `Post` добавлено поле `author = ForeignKey(settings.AUTH_USER_MODEL, on_delete=CASCADE, related_name="posts", null=True, blank=True)`; миграция `0002_post_author` создана и применена |
| B | да | `SignUpForm` в `pages/forms.py`; view `signup`; `LoginView` и `LogoutView` подключены в `course_project/urls.py`; шаблоны `registration/login.html` и `registration/signup.html` |
| C | да | `@login_required` на `post_create`, `my_posts`, `post_edit`; в `settings.py` заданы `LOGIN_URL = "login"`, `LOGIN_REDIRECT_URL = "blog:post_list"`, `LOGOUT_REDIRECT_URL = "index"` |
| D | да | При создании `post.author = request.user`; `post_edit` использует `get_object_or_404(Post, pk=pk, author=request.user)` (чужая запись → 404); страница «Мои записи» с фильтром по автору |
| E | да | Отчёт заполнен; auth-меню в `base.html`; автор отображается на детальной странице |

## 4. Ответы на вопросы

**Аутентификация vs авторизация.** Аутентификация отвечает на вопрос «кто вы» (логин + пароль → Django узнаёт пользователя). Авторизация отвечает на вопрос «что вам можно» (например, только автор может редактировать свой черновик).

**Сессия и `request.user`.** Сессия — механизм, при котором сервер узнаёт браузер между запросами (cookie `sessionid` + данные на сервере). После успешного входа Django сохраняет в сессии, какой пользователь вошёл. В каждой view доступен `request.user`: для гостя — `AnonymousUser` (`is_authenticated=False`), для вошедшего — `User` (`is_authenticated=True`).

**Зачем `@login_required` и `LOGIN_URL`.** `@login_required` на view перенаправляет неаутентифицированного пользователя на страницу входа. `LOGIN_URL` задаёт имя маршрута (или URL), куда идёт редирект; стандартный `LoginView` поддерживает параметр `?next=` для возврата на исходный URL после входа.

**`ForeignKey` и `related_name`.** `ForeignKey` — поле модели для связи «многие к одному»: много записей `Post` ссылаются на одного `User`. `related_name="posts"` задаёт имя обратной связи: у пользователя доступны его записи как `user.posts.all()`.

**Почему logout через POST.** В современных версиях Django выход должен идти через POST с CSRF-токеном (а не GET), чтобы сторонний сайт не мог разлогинить пользователя простой ссылкой/картинкой. Форма с `{% csrf_token %}` защищает от подделки запроса.

## 5. Фрагменты кода

**`blog/views.py` — `post_create`:**

```python
@login_required
def post_create(request):
    if request.method == "POST":
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.slug = _unique_slug(post.title)
            post.is_published = False
            post.author = request.user
            post.save()
            messages.success(request, "Черновик сохранён.")
            return redirect("blog:my_posts")
    else:
        form = PostForm()
    return render(request, "blog/post_form.html", {"form": form, "page_title": "Новая запись"})
```

**`blog/views.py` — `post_edit`:**

```python
@login_required
def post_edit(request, pk):
    post = get_object_or_404(Post, pk=pk, author=request.user)
    ...
```

## 6. Проверка в shell

```text
>>> from django.contrib.auth.models import User
>>> from blog.models import Post
>>> user = User.objects.get(username="123456789")
>>> Post.objects.filter(author=user).count()
2
```

## 7. Скриншоты

1. Форма регистрации `/accounts/register/` — `screenshots/practicum_07/01_signup.png` (задание B)
2. Форма входа `/accounts/login/` — `screenshots/practicum_07/02_login.png` (задание B)
3. Страница «Мои записи» `/posts/my/` (записи пользователя, ссылка «Изменить») — `screenshots/practicum_07/03_my_posts.png` (задание D)
4. Попытка редактирования чужой записи → 404 — `screenshots/practicum_07/04_404_foreign_edit.png` (задание D)
5. Детальная страница с автором (`Автор: 123456789`) — `screenshots/practicum_07/05_detail_author.png` (задание D)
6. Shell: `Post.objects.filter(author=user).count()` → 2 — `screenshots/practicum_07/06_shell_author_count.png` (задание E)