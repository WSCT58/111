from django.contrib import admin
from django.urls import path, re_path, include
from django.conf.urls.static import static
from django.conf import settings
from django.contrib.auth import logout
from django.shortcuts import redirect

from blog.views import Index, Friends, Detail, Archive, CategoryList, CategoryView, TagList, TagView, About, CreateArticle, EditArticle, MyArticles

# 创建一个简单的注销函数视图
def custom_logout(request):
    """处理所有注销请求，支持GET和POST方法"""
    logout(request)  # 调用Django的logout函数清除会话
    return redirect('index')  # 重定向到首页

# 直接覆盖Django admin的默认注销视图
admin.site.logout = custom_logout

urlpatterns = [
    # 配置注销路由
    path('logout/', custom_logout, name='logout'),
    
    # 配置其他路由
    path('admin/', admin.site.urls),

    # 首页
    path('', Index.as_view(), name='index'),

    # 友情链接
    path('friends/', Friends.as_view(), name='friends'),

    # 创建文章
    path('article/create/', CreateArticle.as_view(), name='create_article'),

    # 编辑文章
    path('article/edit/<int:pk>/', EditArticle.as_view(), name='edit_article'),

    # 后台 markdown 编辑器配置
    path('mdeditor/', include('mdeditor.urls')),

    # 文章详情
    re_path(r'article/av(?P<pk>\d+)', Detail.as_view(), name='detail'),

    # 文章归档
    path('article/', Archive.as_view(), name='archive'),

    # 分类统计
    path(r'category/', CategoryList.as_view(), name='category'),

    # 文章分类
    re_path(r'category/cg(?P<pk>\d+)', CategoryView.as_view(), name='article_category'),

    # 标签统计
    path(r'tag/', TagList.as_view(), name='tag'),

    # 文章标签
    re_path(r'tag/tg(?P<pk>\d+)', TagView.as_view(), name='article_tag'),

    # 关于本站
    path('about/', About.as_view(),name='about'),
    
    # 我的文章列表
    path('my_articles/', MyArticles.as_view(), name='my_articles'),
]

# 设置后台名称
admin.site.site_header = 'ZZF的博客后台'
admin.site.site_title = 'python实验博客后台'

if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATICFILES_DIRS[0])
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)