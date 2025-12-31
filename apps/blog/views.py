import random
import datetime
import mistune
from operator import itemgetter
from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic.base import View
from django.conf import settings
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from django.contrib.auth import logout

from .models import Links, Article, Category, Tag
from .forms import ArticleForm


def global_setting(request):
    """
    将settings里面的变量 注册为全局变量
    """
    active_categories = Category.objects.filter(active=True).order_by('index')
    return {
        'SITE_NAME': settings.SITE_NAME,
        'SITE_DESC': settings.SITE_DESCRIPTION,
        'SITE_KEY': settings.SECRET_KEY,
        'SITE_MAIL': settings.SITE_MAIL,
        'SITE_ICP': settings.SITE_ICP,
        'SITE_ICP_URL': settings.SITE_ICP_URL,
        'SITE_TITLE': settings.SITE_TITLE,
        'SITE_TYPE_CHINESE': settings.SITE_TYPE_CHINESE,
        'SITE_TYPE_ENGLISH': settings.SITE_TYPE_ENGLISH,
        'active_categories': active_categories
    }


class Index(View):
    """
    首页展示
    """
    def get(self, request):
        all_articles = Article.objects.all().order_by('-create_date')
        top_articles = Article.objects.filter(is_recommend=1)
        
        # 首页分页功能
        try:
            page = request.GET.get('page', 1)
        except PageNotAnInteger:
            page = 1

        p = Paginator(all_articles, 9)
        try:
            articles = p.page(page)
        except EmptyPage:
            articles = p.page(p.num_pages)

        return render(request, 'index.html', {
            'all_articles': articles,
            'top_articles': top_articles,
        })


class Friends(View):
    """
    友链链接展示
    """
    def get(self, request):
        links = Links.objects.all()
        card_num = random.randint(1, 10)
        return render(request, 'friends.html', {
            'links': links,
            'card_num': card_num,
        })


class Detail(View):
    """文章详情页"""

    def get(self, request, pk):
        article = get_object_or_404(Article, pk=pk)
            
        article.viewed()
        
        # 直接使用mistune.html()处理Markdown内容
        try:
            import json
            # 尝试解析JSON内容，提取纯文本
            content_data = json.loads(article.content)
            # 这里假设content_data是一个包含text字段的结构
            # 实际结构可能需要根据MDTextField的输出调整
            raw_content = ""
            for item in content_data:
                if item["type"] == "paragraph":
                    for child in item["children"]:
                        if child["type"] == "text":
                            raw_content += child["raw"] + "\n\n"
            detail_html = mistune.html(raw_content)
        except (json.JSONDecodeError, KeyError, TypeError):
            # 如果不是JSON格式或解析失败，直接处理
            detail_html = mistune.html(article.content)

        # 获取上一篇和下一篇文章
        try:
            prev_article = Article.objects.filter(id__lt=pk).order_by('-id').first()
        except:
            prev_article = None
        try:
            next_article = Article.objects.filter(id__gt=pk).order_by('id').first()
        except:
            next_article = None

        return render(request, 'detail.html', {
            'article': article,
            'detail_html': detail_html,
            'prev_article': prev_article,
            'next_article': next_article,
        })

    """详情视图的post请求(暂时没用)"""

    def post(self, request, *args, **kwargs):
        return self.get(request, *args, **kwargs)


class Archive(View):
    """
    文章归档
    """
    def get(self, request):
        all_articles = Article.objects.all().order_by('-create_date')
        all_date = all_articles.values('create_date')
        latest_date = all_date[0]['create_date']
        all_date_list = []
        for i in all_date:
            all_date_list.append(i['create_date'].strftime("%Y-%m-%d"))

        # 遍历1年的日期
        end = datetime.date(latest_date.year, latest_date.month, latest_date.day)
        begin = datetime.date(latest_date.year-1, latest_date.month, latest_date.day)
        d = begin
        date_list = []
        temp_list = []

        delta = datetime.timedelta(days=1)
        while d <= end:
            day = d.strftime("%Y-%m-%d")
            if day in all_date_list:
                temp_list.append(day)
                temp_list.append(all_date_list.count(day))
            else:
                temp_list.append(day)
                temp_list.append(0)
            d += delta
            date_list.append(temp_list)
            temp_list = []

        # 文章归档分页
        try:
            page = request.GET.get('page', 1)
        except PageNotAnInteger:
            page = 1

        p = Paginator(all_articles, 10)
        try:
            articles = p.page(page)
        except EmptyPage:
            articles = p.page(p.num_pages)

        return render(request, 'archive.html', {
            'all_articles': articles,
            'date_list': date_list,
            'end': str(end),
            'begin': str(begin),
        })


class CategoryList(View):
    def get(self, request):
        categories = Category.objects.all()

        return render(request, 'category.html', {
            'categories': categories,
        })


class CategoryView(View):
    """
    分类文章列表
    """
    def get(self, request, pk):
        category = get_object_or_404(Category, pk=pk)
        all_articles = category.article_set.all().order_by('-create_date')

        # 分类文章分页
        try:
            page = request.GET.get('page', 1)
        except PageNotAnInteger:
            page = 1

        p = Paginator(all_articles, 9)
        try:
            articles = p.page(page)
        except EmptyPage:
            articles = p.page(p.num_pages)

        return render(request, 'category.html', {
            'all_articles': articles,
            'category': category,
        })


class TagList(View):
    def get(self, request):
        tags = Tag.objects.all()
        return render(request, 'tag.html', {
            'tags': tags,
        })


class TagView(View):
    """
    标签文章列表
    """
    def get(self, request, pk):
        tag = get_object_or_404(Tag, pk=pk)
        all_articles = tag.article_set.all().order_by('-create_date')

        # 标签文章分页
        try:
            page = request.GET.get('page', 1)
        except PageNotAnInteger:
            page = 1

        p = Paginator(all_articles, 9)
        try:
            articles = p.page(page)
        except EmptyPage:
            articles = p.page(p.num_pages)

        return render(request, 'tag.html', {
            'all_articles': articles,
            'tag': tag,
        })


class About(View):
    def get(self, request):
        articles = Article.objects.all().order_by('-create_date')
        categories = Category.objects.all()
        tags = Tag.objects.all()

        all_date = articles.values('create_date')

        latest_date = all_date[0]['create_date']
        end_year = latest_date.strftime("%Y")
        end_month = latest_date.strftime("%m")
        date_list = []
        for i in range(int(end_month), 13):
            date = str(int(end_year)-1)+'-'+str(i)
            date_list.append(date)

        for j in range(1, int(end_month)+1):
            date = end_year + '-' + str(j)
            date_list.append(date)

        value_list = []
        all_date_list = []
        for i in all_date:
            all_date_list.append(i['create_date'].strftime("%Y-%m"))

        for i in date_list:
            value_list.append(all_date_list.count(i))

        temp_list = []  # 临时集合
        tags_list = []  # 存放每个标签对应的文章数
        tags = Tag.objects.all()
        for tag in tags:
            temp_list.append(tag.name)
            temp_list.append(len(tag.article_set.all()))
            tags_list.append(temp_list)
            temp_list = []

        tags_list.sort(key=lambda x: x[1], reverse=True)  # 根据文章数排序

        top10_tags = []
        top10_tags_values = []
        for i in tags_list[:10]:
            top10_tags.append(i[0])
            top10_tags_values.append(i[1])

        return render(request, 'about.html', {
            'articles': articles,
            'categories': categories,
            'tags': tags,
            'date_list': date_list,
            'value_list': value_list,
            'top10_tags': top10_tags,
            'top10_tags_values': top10_tags_values
        })


@method_decorator(login_required, name='dispatch')
class CreateArticle(View):
    """
    创建文章
    """
    def get(self, request):
        form = ArticleForm()
        return render(request, 'write_article.html', {
            'form': form
        })

    def post(self, request):
        form = ArticleForm(request.POST)
        if form.is_valid():
            article = form.save(commit=False)
            # 设置文章作者为当前用户
            article.author = request.user
            article.save()
            return redirect('blog:detail', pk=article.pk)
        else:
            return render(request, 'write_article.html', {
                'form': form
            })


@method_decorator(login_required, name='dispatch')
class EditArticle(View):
    """
    编辑文章
    """
    def get(self, request, pk):
        article = get_object_or_404(Article, pk=pk)
        
        # 检查权限：只有超级用户或文章作者可以编辑
        if not request.user.is_superuser and article.author != request.user:
            return redirect('blog:index')
        
        form = ArticleForm(instance=article)
        return render(request, 'write_article.html', {
            'form': form,
            'article_id': pk
        })

    def post(self, request, pk):
        article = get_object_or_404(Article, pk=pk)
        
        # 检查权限：只有超级用户或文章作者可以编辑
        if not request.user.is_superuser and article.author != request.user:
            return redirect('blog:index')
        
        form = ArticleForm(request.POST, instance=article)
        if form.is_valid():
            form.save()
            return redirect('blog:detail', pk=pk)
        else:
            return render(request, 'write_article.html', {
                'form': form,
                'article_id': pk
            })


@method_decorator(login_required, name='dispatch')
class MyArticles(View):
    """
    用户文章管理
    """
    def get(self, request):
        if not request.user.is_authenticated:
            return redirect('login')
        
        # 获取当前用户的文章
        articles = Article.objects.filter(author=request.user).order_by('-create_date')
        
        # 分页
        try:
            page = request.GET.get('page', 1)
        except PageNotAnInteger:
            page = 1
        p = Paginator(articles, 5)
        try:
            articles = p.page(page)
        except EmptyPage:
            articles = p.page(p.num_pages)
        
        return render(request, 'my_articles.html', {'articles': articles})


class CustomLogout(View):
    """自定义注销视图，确保用户可以正常退出"""
    def get(self, request):
        logout(request)  # 调用Django的logout函数清除会话
        return redirect('index')  # 重定向到首页
    
    def post(self, request):
        # 支持POST请求，用于处理管理后台的注销
        logout(request)  # 调用Django的logout函数清除会话
        return redirect('index')  # 重定向到首页