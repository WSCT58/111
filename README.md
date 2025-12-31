# 📝 Django-Hexo-Matery 博客系统

![Python](https://img.shields.io/badge/Python-3.11%2B-blue) ![Django](https://img.shields.io/badge/Django-6.0-green) ![Markdown](https://img.shields.io/badge/Markdown-Supported-orange)

**一个基于 Django 6.0 开发的现代化博客系统。本项目以教材练习为基础，融合了 Hexo-Matery 主题风格，实现了 Markdown 编辑、权限分级管理，并创新性地引入了樱花飘落、粒子特效等沉浸式前端交互，以及可视化的日历归档功能。**

---

## 🚀 项目概览 (Abstract)

本项目旨在通过 Django 框架构建一个功能完备的内容管理系统。
- **基础层面**：完美实现了《Python编程：从入门到实践》中 **Task 19-1 (Blog)** 和 **Task 19-5 (Protected Blog)** 的所有核心要求。
- **进阶层面**：参照 Hexo-Matery 主题重构了前端交互，引入了富文本支持、分类标签系统。
- **创新层面**：特别设计了**沉浸式动态背景（樱花/粒子）**、**可视化日历归档**以及**个人品牌展示**模块，显著提升了用户体验和界面美感。

---

## 📊 任务实现与创新点 (Tasks & Innovations)

### 🟢 第一阶段：基础博客架构 (Task 19-1 Implementation)

> **任务要求**：创建 Blog 项目与应用；定义包含标题、内容、日期的 `BlogPost` 模型；实现超级用户管理；首页按时间展示文章；创建发布和编辑文章的表单。

#### ✅ 任务完成情况：
1. **项目架构**：创建了项目 `Django_Hexo_Matery` 及应用 `apps/blog`。
2. **数据模型**：定义了 `Article` 模型（对应 `BlogPost`），包含 `title`, `body`, `created_time` 等核心字段。
3. **后台管理**：注册了 Django Admin，超级用户可对文章进行增删改查。
4. **首页展示**：首页视图实现了文章列表按 `created_time` 倒序排列。
5. **表单系统**：基于 `ModelForm` 实现了新文章发布页和编辑页。

#### 💡 创新与增强：
- **Markdown 支持**：集成了 `django-mdeditor`，支持 Markdown 实时预览和代码高亮。
- **UI 重构**：首页摒弃了简单的 HTML 列表，采用了响应式卡片设计（Card Design）。

---

### 🔵 第二阶段：受保护的权限系统 (Task 19-5 Implementation)

> **任务要求**：将文章关联到特定用户；文章公开可读；仅注册用户可发布文章；用户只能编辑属于自己的文章。

#### ✅ 任务完成情况：
1. **用户关联**：`Article` 模型中添加了 `author` 外键关联 User。
2. **公开访问**：`index` 和 `detail` 视图对所有访客开放。
3. **发布权限**：在 `new_article` 视图应用了 `@login_required` 装饰器。
4. **编辑保护 (核心)**：
   - 在 `edit_article` 视图中实现了严格的权限校验逻辑。
   - **代码逻辑**：`if article.author != request.user: raise Http404`。确保即使知道 URL，用户也无法修改他人文章。

---

### 🌟 第三阶段：特色功能与创新 (Unique Features)

> **除了完成教材任务外，本项目重点在前端交互和数据可视化上进行了创新。**

#### 1. 🌸 沉浸式前端特效 (Immersive Visual Effects) **[亮点]**
为了摆脱传统 Django 模板的单调感，引入了基于 HTML5 Canvas 和 JS 的复合动态特效，打造全方位的视觉享受：
- **樱花飘落效果 (Sakura Effect)**：全站集成了樱花飘落动画，模拟真实的物理下落轨迹，营造出浪漫唯美的阅读氛围。
- **粒子三角背景 (Geometric Particles)**：在 Banner 区域实现了交互式粒子网络。鼠标移动时，粒子与线条会产生动态连接和磁吸效果，为首页增添了浓厚的科技感。
- **鼠标点击爱心特效 (Heart-Pop Interaction)**：关注微交互体验，引入了**点击反馈机制**。当用户在页面任意位置点击鼠标时，会即时浮现出冉冉升起的爱心动画。这种灵动的交互细节，为静态的阅读过程增添了一份惊喜与趣味。

#### 2. 📅 可视化日历归档 (Calendar Archive) **[亮点]**
抛弃了传统的纯文本列表归档，开发了基于日历的归档页面。
- **功能**：以月历视图展示文章分布，用户可以直观地看到每个日期下发布的文章。
- **交互**：点击特定日期，可弹出或跳转至当天的文章列表，提供了全新的时间维度索引方式。

#### 3. 🎯 个人品牌与作品集 (Portfolio)
- **关于页面**：集成个人简历、技能树动态展示。
- **友情链接/作品集**：集中展示个人项目与外部链接，每个项目卡片独立展示。
---

## 📸 界面预览 (Gallery)

| **核心页面** | **功能解析 (Technical Details)** | 
| :---: | :--- | 
| <img src="screenshots/界面.png" width="350" alt="博客首页"> | **1. 首页与动态特效 (Home & Effects)**<br><ul><li>🌸 **樱花特效**：全屏动态樱花飘落。</li><li>✨ **粒子背景**：Banner 区域的交互式几何线条。</li><li>响应式 Hexo-Matery 风格卡片布局。</li></ul> | 
| <img src="screenshots/日历.png" width="350" alt="日历归档"> | **2. 日历归档系统 (Calendar Archive)**<br><ul><li>📅 **日历视图**：直观展示每月的写作轨迹。</li><li>**交互式索引**：点击日期快速检索当天文章。</li><li>比传统列表归档更直观、更美观。</li></ul> | 
| <img src="screenshots/后台.png" width="350" alt="后台管理"> | **3. 超级用户后台管理 (Superuser Admin)**<br><ul><li>🛠️ **深度定制**：优化了 Django Admin 界面，支持按日期筛选、关键词搜索。</li><li>👑 **权限核心**：超级用户可在此管理所有用户权限，强制重置密码或修改文章归属。</li><li>**数据概览**：直观查看所有文章、标签及用户状态。</li></ul> | 
| <img src="screenshots/友情链接.png" width="350" alt="作品集"> | **4. 作品集/友情链接 (Portfolio)**<br><ul><li>集中展示个人项目与外部链接。</li><li>卡片式设计，支持图标和简介展示。</li></ul> |

---

## 📂 项目结构 (Project Structure)

```bash
Django_Hexo_Matery/
├── apps/
│   └── blog/              # 核心应用
│       ├── models.py      # Article, Category, Tag 模型
│       ├── views.py       # 视图函数与权限校验
│       └── ...
├── templates/             # Hexo-Matery 风格 HTML 模板
│   ├── index.html         # 包含粒子特效的首页
│   ├── layout.html        # 包含樱花脚本的全局布局
│   ├── calendar.html      # 日历归档页
│   └── ...
├── static/                # 静态资源
│   ├── js/
│   │   ├── sakura.js      # 🌸 樱花特效脚本
│   │   └── canvas.js      # ✨ 粒子三角特效脚本
│   └── css/               # 样式文件
└── requirements.txt       # 项目依赖
```

---

## 💻 快速开始 (Quick Start)

### 环境要求
- Python 3.11+
- Django 6.0
- django-mdeditor 0.1.20

### 安装步骤

```bash
# 1. 克隆项目
git clone [repository-url]
cd Django-Hexo-Matery

# 2. 安装依赖
pip install -r requirements.txt

# 3. 数据库迁移
python manage.py makemigrations
python manage.py migrate

# 4. 创建管理员 (Task 19-1 要求)
python manage.py createsuperuser

# 5. 启动服务器
python manage.py runserver
```

### 使用指南
1. **体验特效**：访问首页 `http://127.0.0.1:8000/`，移动鼠标体验头部粒子特效，观察背景樱花飘落。
2. **查看归档**：点击导航栏的“文章归档”或“日历”，体验基于日期的文章检索功能。
3. **后台管理**：访问 `/admin/`，使用超级用户登录，体验深度定制的后台管理功能。

---

## 🤝 贡献与协议

欢迎提交 Pull Request 改进代码。本项目遵循 MIT 开源协议。