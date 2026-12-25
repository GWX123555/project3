# Project 3 — 个人博客（Django）

Python Programming 课程项目三：基于 Django 的公开个人博客。访客无需登录即可阅读全部文章；登录用户可发布文章；只有文章作者（owner）可以编辑自己的文章。

- GitHub 仓库：<https://github.com/GWX123555/project3>
- 作者：郭文欣（学号 2025681018）

## 环境要求

- Python 3.10+
- Django 5.2（见 `requirements.txt`）
- 数据库：SQLite（无需额外安装）

## 本地运行

```bash
# 1. 安装依赖
pip install -r requirements.txt

# 2. 进入项目目录（本 README 所在目录）
cd Blog

# 3. 数据库迁移
python manage.py makemigrations
python manage.py migrate

# 4. 创建超级用户（用于 admin 后台与演示账号 Mina）
python manage.py createsuperuser

# 5. 启动开发服务器
python manage.py runserver
```

浏览器打开：

- 博客首页：http://127.0.0.1:8000/
- 管理后台：http://127.0.0.1:8000/admin/

### 一键准备演示数据（可选）

若不想手动在 admin 后台逐个创建账号和文章，可执行：

```bash
python manage.py seed_demo
```

该命令会幂等地创建以下演示数据：

| 账号 | 密码 | 角色 |
|---|---|---|
| `Mina` | `Mina12345!` | 超级用户（superuser），2 篇初始文章的作者 |
| `Kai` | `Kai12345!` | 普通用户，用于验证跨账号编辑被拒绝 |

也可以按作业要求，用 `createsuperuser` 建好 Mina 后登录 `/admin/`，在 **Blogs → Blog posts** 中手动添加两篇短文章。

> 首页自我介绍已填写为郭文欣（Guo Wenxin），如需调整写作主题可编辑 `blogs/templates/blogs/index.html`。

## 目录结构

```
Blog/
├── Blog/                  # 项目配置（settings.py、urls.py）
├── blogs/
│   ├── models.py          # BlogPost: title / text / date_added / owner
│   ├── forms.py           # NewPostForm、EditPostForm（两个独立表单）
│   ├── views.py           # index / post_detail / new_post / edit_post
│   ├── urls.py            # 页面路由
│   ├── admin.py           # admin 注册
│   ├── templates/blogs/   # 页面模板
│   └── management/commands/seed_demo.py
├── requirements.txt
└── manage.py
```

## 功能与权限验证（对应作业要求 P4）

使用**未登录浏览器窗口**、**Mina 账号**、**Kai 账号**三种会话依次验证：

| 身份 | 操作 | 预期结果 |
|---|---|---|
| 游客 | 打开首页并阅读任意文章 | 显示自我介绍 + 全部带日期的文章，全文可读 |
| 游客 | 访问 `/post/new/` 或 `/post/<id>/edit/` | 重定向到 `/accounts/login/?next=...` |
| Mina | 发布新文章，再编辑其标题 | 新文章出现；编辑后同一篇文章标题更新，刷新后仍存在 |
| Kai | 尝试访问并修改 Mina 的文章（`/post/<id>/edit/`） | 返回 403 Forbidden，原标题不变 |

关键实现位置：`blogs/views.py` 的 `edit_post()` 在**处理表单之前**先判断 `post.owner != request.user`；`new_post()` 使用 `form.save(commit=False)` 后将 `owner` 设为 `request.user`。

## 提交前检查

1. GitHub 仓库包含完整 Django 源码、`requirements.txt`、本 `README.md`；
2. 不要提交 `db.sqlite3` 与 `__pycache__`（已在 `.gitignore` 中忽略）；
3. PDF 实验报告（由 Overleaf 的 LaTeX 源码生成）包含页面流程、个人贡献与三类运行证据截图：
   - 公开首页（含带日期的文章列表）
   - 作者保存编辑后的结果
   - 另一账号尝试同样编辑被拒绝的结果
