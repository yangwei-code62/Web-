# 个人博客 · Personal Blog (Django)

一个用 **Python + Django** 实现的个人博客：访客无需登录即可阅读全部文章，登录用户可以发布文章，并且**只能修改自己写的文章**。

- 项目名：`Blog`　应用名：`blogs`　模型：`BlogPost`
- 技术栈：Python 3.13、Django 5.2、SQLite、Bootstrap 5（Clean Blog 主题）

---

## 功能一览

| 功能 | 说明 |
|---|---|
| 公开首页 | 展示作者介绍与全部文章，按发布时间倒序，显示标题、摘要、作者、日期 |
| 文章详情 | 阅读全文，支持在正文中插入图片（`![图注](/static/...)`） |
| 登录 / 注册 / 登出 | 注册后自动登录；未登录访问发帖或编辑会被引导到登录页 |
| 发布文章 | 填写标题和正文，作者自动设为当前登录用户 |
| 编辑文章 | 载入原标题和正文，保存后更新**同一条**记录；仅作者本人可改 |
| 权限控制 | 非作者访问编辑页返回 **403**，未登录返回 **302** 到登录页，文章不存在返回 **404** |
| 个人主页 | `/about/` 展示头像、简介和项目信息 |
| 后台管理 | `/admin/` 可管理文章与用户（仅超级用户 / staff） |

## 权限规则

| 谁 | 读文章 | 发布 | 编辑自己的文章 | 编辑别人的文章 |
|---|---|---|---|---|
| 未登录访客 | ✅ | ❌ 跳转登录页 | ❌ 跳转登录页 | ❌ 跳转登录页 |
| 登录用户 | ✅ | ✅ | ✅ | ❌ 403 |
| 作者本人 | ✅ | ✅ | ✅ 更新同一条记录 | — |

## 页面路由

| 地址 | 说明 | 是否需要登录 |
|---|---|---|
| `/` | 首页，作者介绍 + 文章列表 | 否 |
| `/about/` | 个人主页 | 否 |
| `/post/<id>/` | 文章详情 | 否 |
| `/post/new/` | 发布新文章 | 是 |
| `/post/<id>/edit/` | 编辑文章（仅作者） | 是 |
| `/register/` | 注册账号 | 否 |
| `/accounts/login/`、`/accounts/logout/` | 登录、登出 | — |
| `/admin/` | Django 后台 | 超级用户 |

## 本地运行

环境要求：Python 3.10+（开发时使用 3.13），Windows / macOS / Linux 均可。

```powershell
# 1. 获取代码
git clone https://github.com/yangwei-code62/Web-.git
cd Web-

# 2. 创建并激活虚拟环境
python -m venv .venv
.\.venv\Scripts\Activate.ps1          # Windows PowerShell
# source .venv/bin/activate           # macOS / Linux

# 3. 安装依赖
pip install -r requirements.txt

# 4. 初始化数据库（生成 db.sqlite3 与文章表）
python manage.py migrate

# 5. 创建后台管理员（按提示输入用户名、邮箱、密码）
python manage.py createsuperuser

# 6. 启动开发服务器
python manage.py runserver
```

浏览器打开 <http://127.0.0.1:8000/> 即可看到博客首页。

### 准备演示数据

数据库文件不随仓库提交，首次运行后需要两条初始文章：

1. 打开 <http://127.0.0.1:8000/admin/>，用刚才创建的超级用户登录
2. 进入 **Blog posts → 增加**，发布两篇文章
3. 如需演示权限流程，再在 **用户** 中新增两个普通账号（如 `Mina`、`Kai`）

> 也可以直接在前台注册账号，或访问 `/admin/` 管理所有用户。

## 项目结构

```text
myblog/
├── manage.py
├── requirements.txt
├── Blog/                       # 项目配置
│   ├── settings.py             # 应用注册、中文、上海时区、登录跳转
│   └── urls.py                 # admin / accounts / blogs 总路由
└── blogs/                      # 博客应用
    ├── models.py               # BlogPost：title、text、date_added、owner
    ├── forms.py                # BlogPostForm：只暴露 title、text
    ├── views.py                # home、about、post_detail、post_new、post_edit、register
    ├── urls.py                 # 应用内路由
    ├── admin.py                # 后台注册，列表显示标题 / 作者 / 时间
    ├── templatetags/
    │   └── blog_extras.py      # 正文插图渲染与摘要纯文本过滤器
    ├── templates/
    │   ├── 403.html            # 自定义“无权编辑”页面
    │   ├── blogs/              # base、home、about、post_detail、post_form、register
    │   └── registration/       # login.html
    ├── static/blogs/           # 样式、脚本、背景图、头像、文章插图
    └── migrations/             # 数据库迁移文件
```

## 关键实现

- **数据模型**：`BlogPost` 的 `owner` 是指向用户表的外键，`date_added` 使用 `auto_now_add=True` 自动记录创建时间。
- **作者不可伪造**：`BlogPostForm` 的 `fields` 只有 `title` 和 `text`；新建时视图执行 `post.owner = request.user`，作者只来自登录会话。
- **新建与编辑分离**：两个独立视图共用同一表单，编辑时传入 `instance=post`，因此保存更新的是原记录。
- **先校验再处理表单**：`post_edit` 第一步判断 `post.owner != request.user`，不成立才处理表单，非作者直接 `PermissionDenied`（403）。
- **状态码**：正常渲染返回 200；`get_object_or_404` 返回 404；`PermissionDenied` 返回 403；`@login_required` 返回 302 到登录页。

## 主题与许可

页面主题基于 [Clean Blog — Start Bootstrap](https://startbootstrap.com/theme/clean-blog)（MIT 协议），已适配为 Django 模板并改为深色配色；许可文本见 `blogs/static/blogs/LICENSE-clean-blog.txt`。
