#!/usr/bin/env python3
"""
测试用户文章权限功能
"""

import os
import django
import sys

# 添加项目路径到系统路径
project_path = os.path.abspath(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, project_path)

# 配置Django环境
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Django_Hexo_Matery.settings')
django.setup()

from django.test import Client
from django.contrib.auth.models import User
from apps.blog.models import Article, Category, Tag


def test_user_article_permissions():
    """测试普通用户只能查看和编辑自己的文章"""
    print("=== 测试用户文章权限功能 ===")
    
    # 创建测试用户
    user1 = User.objects.create_user(username='testuser1', password='testpass1')
    user2 = User.objects.create_user(username='testuser2', password='testpass2')
    superuser = User.objects.create_superuser(username='admin', password='adminpass')
    
    # 创建测试分类和标签
    category = Category.objects.create(name='测试分类')
    tag = Tag.objects.create(name='测试标签')
    
    # 创建测试文章
    article1 = Article.objects.create(
        title='用户1的文章',
        content='这是用户1的文章内容',
        author=user1,
        category=category
    )
    article1.tag.add(tag)
    
    article2 = Article.objects.create(
        title='用户2的文章',
        content='这是用户2的文章内容',
        author=user2,
        category=category
    )
    article2.tag.add(tag)
    
    # 创建测试客户端
    client = Client()
    
    print("\n1. 测试用户1登录后访问自己的文章")
    client.login(username='testuser1', password='testpass1')
    response = client.get(f'/detail/{article1.id}/')
    print(f"   用户1访问自己的文章: HTTP {response.status_code}")
    assert response.status_code == 200, "用户1应该能访问自己的文章"
    
    print("\n2. 测试用户1登录后访问用户2的文章")
    response = client.get(f'/detail/{article2.id}/')
    print(f"   用户1访问用户2的文章: HTTP {response.status_code}")
    assert response.status_code == 302, "用户1不应该能访问用户2的文章"
    
    print("\n3. 测试用户2登录后访问自己的文章")
    client.login(username='testuser2', password='testpass2')
    response = client.get(f'/detail/{article2.id}/')
    print(f"   用户2访问自己的文章: HTTP {response.status_code}")
    assert response.status_code == 200, "用户2应该能访问自己的文章"
    
    print("\n4. 测试用户2登录后访问用户1的文章")
    response = client.get(f'/detail/{article1.id}/')
    print(f"   用户2访问用户1的文章: HTTP {response.status_code}")
    assert response.status_code == 302, "用户2不应该能访问用户1的文章"
    
    print("\n5. 测试超级用户登录后访问所有文章")
    client.login(username='admin', password='adminpass')
    response = client.get(f'/detail/{article1.id}/')
    print(f"   超级用户访问用户1的文章: HTTP {response.status_code}")
    assert response.status_code == 200, "超级用户应该能访问用户1的文章"
    
    response = client.get(f'/detail/{article2.id}/')
    print(f"   超级用户访问用户2的文章: HTTP {response.status_code}")
    assert response.status_code == 200, "超级用户应该能访问用户2的文章"
    
    print("\n6. 测试用户1的文章列表")
    client.login(username='testuser1', password='testpass1')
    response = client.get('/my_articles/')
    print(f"   用户1访问我的文章: HTTP {response.status_code}")
    assert response.status_code == 200, "用户1应该能访问我的文章列表"
    
    print("\n7. 测试用户1编辑自己的文章")
    response = client.get(f'/edit_article/{article1.id}/')
    print(f"   用户1编辑自己的文章: HTTP {response.status_code}")
    assert response.status_code == 200, "用户1应该能编辑自己的文章"
    
    print("\n8. 测试用户1编辑用户2的文章")
    response = client.get(f'/edit_article/{article2.id}/')
    print(f"   用户1编辑用户2的文章: HTTP {response.status_code}")
    assert response.status_code == 302, "用户1不应该能编辑用户2的文章"
    
    print("\n=== 所有测试通过！用户文章权限功能正常工作 ===")
    
    # 清理测试数据
    Article.objects.all().delete()
    Tag.objects.all().delete()
    Category.objects.all().delete()
    User.objects.all().delete()


if __name__ == '__main__':
    test_user_article_permissions()
