from django.contrib import admin
from django.contrib.auth import views as auth_views
from django.urls import include, path

from pages import views as pages_views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("accounts/register/", pages_views.signup, name="signup"),
    path(
        "accounts/login/",
        auth_views.LoginView.as_view(template_name="registration/login.html"),
        name="login",
    ),
    path(
        "accounts/logout/",
        auth_views.LogoutView.as_view(),
        name="logout",
    ),
    path("", include("pages.urls")),
    path("posts/", include("blog.urls")),
]

handler404 = "pages.views.page_not_found"
handler500 = "pages.views.server_error"