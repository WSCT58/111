import os
import django

# 设置Django环境
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "Django_Hexo_Matery.settings")
django.setup()

from django.contrib.auth.models import User, Permission
from django.contrib.contenttypes.models import ContentType
from blog.models import Article

# 调试：查看所有权限
print("=== 调试信息 ===")
content_type = ContentType.objects.get_for_model(Article)
print(f"Article模型的ContentType: {content_type}")

# 列出所有与Article相关的权限
print("\n所有与Article相关的权限:")
all_permissions = Permission.objects.filter(content_type=content_type)
for perm in all_permissions:
    print(f"- {perm.codename}: {perm.name}")

# 更新所有普通用户的权限
print("\n正在更新用户权限...")
# 修改查询条件：为所有非超级用户添加权限，不管他们的is_staff属性是什么
users = User.objects.filter(is_superuser=False)

# 获取需要的权限
permissions = []
for codename in ['add_article', 'change_article', 'view_article', 'delete_article']:
    try:
        perm = Permission.objects.get(content_type=content_type, codename=codename)
        permissions.append(perm)
        print(f"✓ 获取到权限: {codename}")
    except Permission.DoesNotExist:
        print(f"✗ 未找到权限: {codename}")

if permissions:
    for user in users:
        user.is_staff = True
        user.save()
        
        # 移除所有现有的文章权限（修复：使用正确的方法清除权限）
        # 方法1：直接清除所有权限，然后重新添加
        # user.user_permissions.clear()
        
        # 方法2：只清除与Article相关的权限
        article_perms = user.user_permissions.filter(content_type=content_type)
        for perm in article_perms:
            user.user_permissions.remove(perm)
        
        # 添加新权限
        user.user_permissions.add(*permissions)
        print(f"\n已更新用户: {user.username}")
        print(f"- 是否为超级用户: {user.is_superuser}")
        print(f"- 是否为员工: {user.is_staff}")
        print(f"- 文章权限数: {user.user_permissions.filter(content_type=content_type).count()}")
        print(f"- 总权限数: {user.user_permissions.count()}")
else:
    print("\n未找到任何文章权限，无法更新用户权限")

print("\n=== 最终用户信息 ===")
for user in User.objects.all():
    article_perms = user.user_permissions.filter(content_type=content_type).count()
    print(f"用户名: {user.username}, 是否为超级用户: {user.is_superuser}, 是否为员工: {user.is_staff}, 文章权限数: {article_perms}, 总权限数: {user.user_permissions.count()}")