from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.shortcuts import get_object_or_404, redirect, render
from django.utils.text import slugify
from django.views.decorators.http import require_POST

from .forms import PostForm
from .models import Post, PostLike


def _unique_slug(title: str) -> str:
    base = slugify(title)[:180] or "post"
    slug = base
    counter = 2
    while Post.objects.filter(slug=slug).exists():
        slug = f"{base}-{counter}"
        counter += 1
    return slug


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

    context = {
        "page_obj": page_obj,
        "page_title": "Все записи",
    }
    return render(request, "blog/post_list.html", context)


def post_detail(request, slug):
    post = get_object_or_404(Post, slug=slug, is_published=True)
    likes_count = PostLike.objects.filter(post=post).count()
    user_has_liked = False
    if request.user.is_authenticated:
        user_has_liked = PostLike.objects.filter(post=post, user=request.user).exists()
    context = {
        "post": post,
        "likes_count": likes_count,
        "user_has_liked": user_has_liked,
    }
    return render(request, "blog/post_detail.html", context)


@login_required
@require_POST
def post_like_toggle(request, slug):
    post = get_object_or_404(Post, slug=slug, is_published=True)
    like, created = PostLike.objects.get_or_create(user=request.user, post=post)
    if created:
        messages.success(request, "Лайк поставлен.")
    else:
        like.delete()
        messages.success(request, "Лайк убран.")
    return redirect("blog:post_detail", slug=post.slug)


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

    return render(
        request,
        "blog/post_form.html",
        {"form": form, "page_title": "Новая запись"},
    )


@login_required
def my_posts(request):
    posts = Post.objects.filter(author=request.user).order_by("-created_at")
    return render(request, "blog/my_posts.html", {"posts": posts})


@login_required
def post_edit(request, pk):
    post = get_object_or_404(Post, pk=pk, author=request.user)
    if request.method == "POST":
        form = PostForm(request.POST, instance=post)
        if form.is_valid():
            updated = form.save(commit=False)
            if updated.slug != post.slug:
                updated.slug = _unique_slug(updated.title)
            updated.save()
            messages.success(request, "Запись обновлена.")
            return redirect("blog:my_posts")
    else:
        form = PostForm(instance=post)

    return render(
        request,
        "blog/post_form.html",
        {"form": form, "page_title": "Редактирование", "post": post},
    )