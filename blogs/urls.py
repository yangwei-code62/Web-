from django.urls import path
from . import views

app_name = "blogs"        # 有了它，模板里才能写 {% url 'blogs:home' %}

urlpatterns = [
    path("", views.home, name="home"),
    path("about/", views.about, name="about"),
    path("post/new/", views.post_new, name="post_new"),
    path("post/<int:pk>/", views.post_detail, name="post_detail"),
    path("post/<int:pk>/edit/", views.post_edit, name="post_edit"),
    path("register/", views.register, name="register"),
]
