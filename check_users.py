import os
import django

# 设置Django环境
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "Django_Hexo_Matery.settings")
django.setup()

from django.contrib.auth.models import User

# 查看所有用户
print("当前数据库中的用户信息：")
for user in User.objects.all():
    print(f"用户名: {user.username}")
    print(f"邮箱: {user.email}")
    print(f"是否激活: {user.is_active}")
    print(f"是否为员工(可登录后台): {user.is_staff}")
    print(f"是否为超级用户: {user.is_superuser}")
    print("-" * 50)