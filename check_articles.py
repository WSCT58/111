import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Django_Hexo_Matery.settings')
import django
django.setup()
from blog.models import Article

print('现有文章数量:', Article.objects.count())
for article in Article.objects.all():
    print(f'\n文章ID: {article.id}')
    print(f'标题: {article.title}')
    print(f'作者: {article.author}')
    print(f'内容长度: {len(article.content)}')
    print(f'内容预览: {article.content[:200]}...')