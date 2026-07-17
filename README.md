# FastAPI Book API

一个面向学习与作品展示的异步图书管理 API，使用 FastAPI、Pydantic 和 SQLAlchemy 2.0 实现完整 CRUD。

## 功能

- 图书列表、分页与书名模糊搜索
- 根据 ID 查询单本图书
- 新增、部分更新和删除图书
- Pydantic 请求参数校验
- SQLAlchemy 异步会话
- 404 异常处理
- 自动生成 Swagger 文档
- 基础接口测试

## 快速开始

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

默认使用 SQLite，便于直接运行。需要 MySQL 时复制环境变量示例：

```bash
set DATABASE_URL=mysql+aiomysql://root:password@localhost:3306/fastapi_books?charset=utf8mb4
```

打开：`http://127.0.0.1:8000/docs`

## API

| 方法 | 地址 | 功能 |
|---|---|---|
| GET | `/books` | 分页查询图书 |
| GET | `/books/{book_id}` | 查询单本图书 |
| POST | `/books` | 新增图书 |
| PATCH | `/books/{book_id}` | 部分更新图书 |
| DELETE | `/books/{book_id}` | 删除图书 |

## 测试

```bash
pytest -q
```

## 学习重点

本项目用于验证异步引擎、会话依赖注入、ORM 模型、Pydantic Schema 和 CRUD 事务处理，不将课堂笔记伪装为生产项目。

## 作者

叶又铭｜长春大学旅游学院人工智能专业｜AI Agent 应用开发方向

