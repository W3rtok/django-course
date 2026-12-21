# Творческий рейтинг

- **ФИО:** Федосеев Всеволод Сергеевич
- **Группа:** 15.07В-ПИ2у/25б
- **Уровень:** 3 (продвинутый)
- **Тема:** Т13 — Лайки
- **Дата сдачи:** 21.12.2026

## Описание

В проект добавлена система лайков записей блога. Создана модель `PostLike` (пользователь + запись + дата), связанная с `User` и `Post` через `ForeignKey`. Ограничение `unique_together = ("user", "post")` гарантирует, что один пользователь может поставить только один лайк одной записи.

На детальной странице записи (`/posts/<slug>/`) отображается счётчик лайков и кнопка «Нравится / Убрать лайк». Кнопка реализована через POST-форму с `{% csrf_token %}` и view `post_like_toggle` с `@login_required`: при первом POST создаётся лайк (`get_or_create`), при повторном — удаляется (toggle). Гости видят счётчик, но вместо кнопки — ссылку на вход с `?next=`.

Действие защищено: неавторизованный пользователь перенаправляется на login; изменять может только авторизованный; лайкать можно только опубликованные записи (`get_object_or_404(..., is_published=True)`). В админке зарегистрирована модель `PostLike`.

## Файлы

- `blog/models.py` — добавлена модель `PostLike`
- `blog/migrations/0003_postlike.py` — миграция
- `blog/admin.py` — регистрация `PostLike` в админке
- `blog/views.py` — `post_detail` (счётчик и флаг `user_has_liked`), `post_like_toggle`
- `blog/urls.py` — маршрут `blog:post_like_toggle`
- `blog/templates/blog/post_detail.html` — счётчик и форма-кнопка лайка
- `static/css/style.css` — стили `.post-likes`, `.like-btn`
- `CREATIVE_REPORT.md` — этот отчёт

## Как проверить

1. `python manage.py migrate` — применить миграцию `0003_postlike`.
2. `python manage.py runserver`.
3. Открыть `/posts/` → выбрать опубликованную запись → деталь.
4. Гостем: виден счётчик `♥ 0` и ссылка «Войдите, чтобы поставить лайк».
5. Войти, нажать «Нравится» → счётчик `♥ 1`, кнопка «Убрать лайк», сообщение «Лайк поставлен.».
6. Нажать «Убрать лайк» → `♥ 0`, сообщение «Лайк убран.».
7. Обновить страницу — состояние лайка сохраняется (хранится в БД).
8. `/admin/blog/postlike/` — видны поставленные лайки.
9. Базовый сценарий `ACCEPTANCE.md` не сломан: список, деталь, создание черновика, «Мои записи», 404, публикация в admin.

## Самооценка по рубрике

- **Соответствие теме и уровню (Т13):** полностью — модель `PostLike`, `unique_together`, toggle POST, счётчик на детальной.
- **MVT и стиль курса:** отдельный view, urls, шаблон по канону (`extends "pages/base.html"`), `app_name = "blog"`.
- **ORM и миграции:** корректные FK, `unique_together`, миграция `0003_postlike` в git.
- **Безопасность:** `@login_required`, CSRF-токен в POST-форме, проверка `is_published=True`, гость лайкнуть не может.
- **UX и оформление:** в стиле `base.html`, сообщения через `messages`, понятные ссылки, кнопка меняет состояние.
- **Документация:** этот файл + README проекта.

## Скриншоты

1. Деталь под гостем: `♥ 0`, ссылка на вход — `screenshots/creative_likes/01_detail_guest.png`
2. Деталь под залогиненным: `♥ 0`, кнопка «Нравится» — `screenshots/creative_likes/02_detail_user_no_like.png`
3. После лайка: `♥ 1`, кнопка «Убрать лайк», сообщение — `screenshots/creative_likes/03_after_like.png`
4. После снятия: `♥ 0`, кнопка «Нравится», сообщение «Лайк убран.» — `screenshots/creative_likes/04_after_unlike.png`
5. Админка `/admin/blog/postlike/` — `screenshots/creative_likes/05_admin_likes.png`
6. `showmigrations blog` — `[X] 0003_postlike` и `python manage.py check` — `screenshots/creative_likes/06_showmigrations.png`

## Демо на защите (3–5 мин)

1. **Демо функции:** деталь под гостем → войти → лайк → счётчик → снятие.
2. **Миграция/check:** показать `showmigrations blog` (`[X] 0003_postlike`) и `python manage.py check`.
3. **2 вопроса по коду:** где `PostLike` (Model), где `post_like_toggle` (View), где `post_detail.html` (Template).
4. **3 шага ACCEPTANCE.md:** главная, `/posts/`, деталь; плюс создание черновика и публикация в админке.
