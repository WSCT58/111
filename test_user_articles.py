import os
import django

# 先配置Django环境
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "Django_Hexo_Matery.settings")
django.setup()

# 然后再导入模型和其他Django组件
from django.test import Client
from django.contrib.auth.models import User
from blog.models import Article, Category

def test_user_article_access():
    """测试普通用户只能访问自己的文章"""
    client = Client()
    
    # 确保有测试用户和文章
    if not User.objects.filter(username='testuser1').exists():
        user1 = User.objects.create_user(username='testuser1', password='password1')
    else:
        user1 = User.objects.get(username='testuser1')
    
    if not User.objects.filter(username='testuser2').exists():
        user2 = User.objects.create_user(username='testuser2', password='password2')
    else:
        user2 = User.objects.get(username='testuser2')
    
    # 为user1创建一篇文章
    if not Article.objects.filter(title='Test Article by user1').exists():
        article1 = Article.objects.create(
            title='Test Article by user1',
            content='This is a test article by user1.',  # 使用普通文本格式，因为MDTextField会处理它
            desc='Test article description',
            author=user1,
            category_id=1,  # 假设已有分类
            is_recommend=False
        )
    else:
        article1 = Article.objects.get(title='Test Article by user1')
    
    # 为user2创建一篇文章
    if not Article.objects.filter(title='Test Article by user2').exists():
        article2 = Article.objects.create(
            title='Test Article by user2',
            content='This is a test article by user2.',  # 使用普通文本格式，因为MDTextField会处理它
            desc='Test article description',
            author=user2,
            category_id=1,  # 假设已有分类
            is_recommend=False
        )
    else:
        article2 = Article.objects.get(title='Test Article by user2')
    
    print("\n=== 测试用户文章访问权限 ===")
    
    # 用户1登录
    client.login(username='testuser1', password='password1')
    
    # 用户1访问自己的文章列表
    response = client.get('/my_articles/')
    print(f"\n1. 用户1访问/my_articles/: 状态码={response.status_code}")
    content = response.content.decode('utf-8')
    if 'Test Article by user1' in content:
        print("   ✓ 用户1可以看到自己的文章")
    else:
        print("   ✗ 用户1看不到自己的文章")
    
    if 'Test Article by user2' not in content:
        print("   ✓ 用户1看不到user2的文章")
    else:
        print("   ✗ 用户1可以看到user2的文章")
    
    # 用户1尝试编辑自己的文章
    response = client.get(f'/article/edit/{article1.id}/')
    print(f"\n2. 用户1尝试编辑自己的文章: 状态码={response.status_code}")
    if response.status_code == 200:
        print("   ✓ 用户1可以编辑自己的文章")
    else:
        print("   ✗ 用户1不能编辑自己的文章")
    
    # 用户1尝试编辑user2的文章
    response = client.get(f'/article/edit/{article2.id}/')
    print(f"\n3. 用户1尝试编辑user2的文章: 状态码={response.status_code}")
    if response.status_code == 302:  # 应该被重定向
        print("   ✓ 用户1不能编辑user2的文章（被重定向）")
    else:
        print("   ✗ 用户1可以编辑user2的文章")
    
    # 用户1登出
    client.logout()
    
    # 用户2登录
    client.login(username='testuser2', password='password2')
    
    # 用户2访问自己的文章列表
    response = client.get('/my_articles/')
    print(f"\n4. 用户2访问/my_articles/: 状态码={response.status_code}")
    content = response.content.decode('utf-8')
    if 'Test Article by user2' in content:
        print("   ✓ 用户2可以看到自己的文章")
    else:
        print("   ✗ 用户2看不到自己的文章")
    
    if 'Test Article by user1' not in content:
        print("   ✓ 用户2看不到user1的文章")
    else:
        print("   ✗ 用户2可以看到user1的文章")
    
    print("\n=== 测试完成 ===")

if __name__ == '__main__':
    test_user_article_access()