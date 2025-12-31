#!/usr/bin/env python
import os
import sys

# 设置 Django 环境路径
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(BASE_DIR, 'apps'))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Django_Hexo_Matery.settings')
import django
django.setup()

from apps.blog.models import Article
from mdeditor.fields import MDTextField

print('Testing MDTextField...')

# 获取一篇文章进行测试
article = Article.objects.first()
if article:
    print('\nArticle found:')
    print('Title:', article.title)
    print('Content type:', type(article.content))
    print('Content:', repr(article.content))  # 使用 repr 查看内容的准确格式
else:
    print('\nNo articles found in database.')

print('\nTest complete.')