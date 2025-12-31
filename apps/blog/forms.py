from django import forms
from .models import Article


class ArticleForm(forms.ModelForm):
    """表单类，用于创建和编辑文章"""
    class Meta:
        model = Article
        fields = ['title', 'desc', 'cover', 'content', 'category', 'tag', 'is_recommend']
        labels = {
            'title': '文章标题',
            'desc': '文章描述',
            'cover': '文章封面',
            'content': '文章内容',
            'category': '文章分类',
            'tag': '文章标签',
            'is_recommend': '是否推荐',
        }
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '请输入文章标题'}),
            'desc': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': '请输入文章描述'}),
            'cover': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '请输入文章封面URL'}),
            'content': forms.Textarea(attrs={'class': 'form-control', 'rows': 10, 'placeholder': '请输入文章内容'}),
        }
