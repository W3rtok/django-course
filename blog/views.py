from django.contrib import messages
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.shortcuts import get_object_or_404, redirect, render
from django.utils.text import slugify

from .forms import PostForm
from .models import Post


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
    return render(request, "blog/post_detail.html", {"post": post})


def post_create(request):
    if request.method == "POST":
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.slug = _unique_slug(post.title)
            post.is_published = False
            post.save()
            messages.success(
                request,
                "Запись сохранена как черновик. После проверки её опубликуют в админке.",
            )
            return redirect("blog:post_list")
    else:
        form = PostForm()

    return render(
        request,
        "blog/post_form.html",
        {"form": form, "page_title": "Новая запись"},
    )