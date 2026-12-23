from django import forms
from .models import BlogPost


class BlogPostForm(forms.ModelForm):
    class Meta:
        model = BlogPost
        fields = ["title", "text"]          # 只让用户填这两项，owner 由视图从登录用户写入
        widgets = {
            "text": forms.Textarea(attrs={"rows": 10}),
        }
        labels = {
            "title": "Title",
            "text": "Text",
        }
