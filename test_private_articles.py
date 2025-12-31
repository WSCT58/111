import os
import django

# 先配置Django环境
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "Django_Hexo_Matery.settings")
django.setup()

# 然后再导入模型和其他Django组件
from django.test import Client
from django.contrib.auth.models import User
from blog.models import Article, Category

def test_private_article_access():
    """测试私有文章的访问权限"""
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
    
    # 确保有分类
    if not Category.objects.filter(id=1).exists():
        category = Category.objects.create(name='测试分类', index=1, active=True)
    else:
        category = Category.objects.get(id=1)
    
    # 为user1创建一篇私有文章
    if not Article.objects.filter(title='Private Article by user1').exists():
        private_article = Article.objects.create(
            title='Private Article by user1',
            content='This is a private article by user1.',
            desc='Private article description',
            author=user1,
            category=category,
            is_recommend=False,
            is_private=True
        )
    else:
        private_article = Article.objects.get(title='Private Article by user1')
    
    # 为user1创建一篇公开文章
    if not Article.objects.filter(title='Public Article by user1').exists():
        public_article = Article.objects.create(
            title='Public Article by user1',
            content='This is a public article by user1.',
            desc='Public article description',
            author=user1,
            category=category,
            is_recommend=False,
            is_private=False
        )
    else:
        public_article = Article.objects.get(title='Public Article by user1')
    
    print("\n=== 测试私有文章访问权限 ===")
    
    # 用户1登录
    client.login(username='testuser1', password='password1')
    
    # 用户1访问自己的私有文章
    response = client.get(f'/article/av{private_article.id}')
    print(f"\n1. 用户1访问自己的私有文章: 状态码={response.status_code}")
    if response.status_code == 200:
        print("   ✓ 用户1可以访问自己的私有文章")
    else:
        print("   ✗ 用户1不能访问自己的私有文章")
    
    # 用户1登出
    client.logout()
    
    # 用户2登录
    client.login(username='testuser2', password='password2')
    
    # 用户2尝试访问user1的私有文章
    response = client.get(f'/article/av{private_article.id}')
    print(f"\n2. 用户2尝试访问user1的私有文章: 状态码={response.status_code}")
    if response.status_code == 302:  # 应该被重定向
        print("   ✓ 用户2不能访问user1的私有文章（被重定向）")
    elif response.status_code == 404:
        print("   ✓ 用户2不能访问user1的私有文章（404未找到）")
    else:
        print("   ✗ 用户2可以访问user1的私有文章")
    
    # 用户2访问user1的公开文章
    response = client.get(f'/article/av{public_article.id}')
    print(f"\n3. 用户2访问user1的公开文章: 状态码={response.status_code}")
    if response.status_code == 200:
        print("   ✓ 用户2可以访问user1的公开文章")
    else:
        print("   ✗ 用户2不能访问user1的公开文章")
    
    # 用户2登出
    client.logout()
    
    # 未登录用户尝试访问私有文章
    response = client.get(f'/article/av{private_article.id}')
    print(f"\n4. 未登录用户尝试访问私有文章: 状态码={response.status_code}")
    if response.status_code == 302:  # 应该被重定向
        print("   ✓ 未登录用户不能访问私有文章（被重定向）")
    elif response.status_code == 404:
        print("   ✓ 未登录用户不能访问私有文章（404未找到）")
    else:
        print("   ✗ 未登录用户可以访问私有文章")
    
    # 未登录用户访问公开文章
    response = client.get(f'/article/av{public_article.id}')
    print(f"\n5. 未登录用户访问公开文章: 状态码={response.status_code}")
    if response.status_code == 200:
        print("   ✓ 未登录用户可以访问公开文章")
    else:
        print("   ✗ 未登录用户不能访问公开文章")
    
    print("\n=== 测试完成 ===")

if __name__ == '__main__':
    test_private_article_access()