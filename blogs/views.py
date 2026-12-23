from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.core.exceptions import PermissionDenied
from django.shortcuts import get_object_or_404, redirect, render

from .forms import BlogPostForm
from .models import BlogPost


def home(request):
    posts = BlogPost.objects.select_related("owner").all()
    return render(request, "blogs/home.html", {"posts": posts})


def about(request):
    return render(request, "blogs/about.html")


def post_detail(request, pk):
    post = get_object_or_404(BlogPost, pk=pk)
    return render(request, "blogs/post_detail.html", {"post": post})


@login_required
def post_new(request):
    if request.method == "POST":
        form = BlogPostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)   # 先不写库，拿到对象
            post.owner = request.user        # 作者 = 当前登录用户
            post.save()                      # 再真正保存；date_added 由 auto_now_add 自动填
            return redirect("blogs:post_detail", pk=post.pk)
    else:
        form = BlogPostForm()
    return render(request, "blogs/post_form.html", {"form": form, "is_edit": False})


@login_required
def post_edit(request, pk):
    post = get_object_or_404(BlogPost, pk=pk)

    # 权限校验：在处理表单之前，先核对当前登录用户是不是文章作者
    if post.owner != request.user:
        raise PermissionDenied("You can only edit your own posts.")

    if request.method == "POST":
        form = BlogPostForm(request.POST, instance=post)   # 绑定到同一篇文章
        if form.is_valid():
            form.save()                                    # 更新原记录，而不是新建
            return redirect("blogs:post_detail", pk=post.pk)
    else:
        form = BlogPostForm(instance=post)                 # 载入已有标题和正文

    return render(request, "blogs/post_form.html", {
        "form": form,
        "is_edit": True,
        "post": post,
    })


def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("blogs:home")
    else:
        form = UserCreationForm()
    return render(request, "blogs/register.html", {"form": form})
