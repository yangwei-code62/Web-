from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("accounts/", include("django.contrib.auth.urls")),   # 登录 /accounts/login/、登出 /accounts/logout/
    path("", include("blogs.urls")),                          # 博客页面交给 blogs 应用处理
]
