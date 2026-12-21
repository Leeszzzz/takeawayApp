# TakeAwayApp 外卖点餐系统

一个前后端分离的外卖点餐项目。用户可以浏览商家和菜品，把菜品加入购物车，提交订单，也可以直接问 AI 助手“我上次点了什么？”

项目最初用 FastAPI 开发，后来用 Spring Boot 实现了同一套接口。两个后端共用 Vue 前端、MySQL 数据库和图片目录，运行时选一个即可。

## 目前实现的功能

- **用户**：手机号注册、登录、修改个人资料、上传头像。
- **菜品**：查看商家和菜品详情，按名称搜索，按商家或分类筛选。
- **订单**：按商家管理购物车，增减菜品数量、计算总价、提交订单、取消未提交的订单、查看历史订单。
- **AI 助手**：查询菜品、当前用户的订单及明细，支持流式回复、查看历史对话、修改标题和归档。

目前主要完成了用户端。商家端和骑手端只搭好了页面框架，菜品规格已建表，还没有接入点餐流程。

## 项目结构

| 目录 | 主要技术 |
| --- | --- |
| [frontend](frontend/) 前端 | Vue 3、Vite、Vue Router、Pinia、Element Plus、Axios |
| [backend_java](backend_java/) Java 后端 | Spring Boot 4、MyBatis-Plus、Spring AI |
| [backend](backend/) Python 后端 | FastAPI、SQLAlchemy、LangChain、LangGraph |

两个后端都使用 BCrypt 保存密码哈希，用 JWT 验证登录身份。MySQL 保存用户、菜品和订单等业务数据，SQLite 保存各自的聊天消息。

## 本地运行

以下命令都从项目根目录开始执行。前端和后端分别在两个终端中运行。

### 1. 准备数据库

已有项目数据库可以跳过这一步。首次运行时，在 MySQL 中新建名为 `takeaway_db` 的空数据库，字符集选择 `utf8mb4`。

1. 在该库执行 [schema.sql](backend_java/sql/schema.sql) 创建数据表。
2. 按需执行一次 [seed.sql](backend_java/sql/seed.sql)，导入一家商家和 20 道菜品。

在 `backend/.env` 中填写本地配置。两个后端默认连接本机的 MySQL，端口为 `3306`，用户名为 `root`。

```dotenv
DATABASE_NAME=takeaway_db
MYSQL_PASSWORD=你的数据库密码
DEEPSEEK_API_KEY=你的DeepSeek密钥
```

Python 后端启动时会初始化 AI 模型，需要配置密钥。Java 后端可以先不填密钥，单独运行点餐功能。

### 2. 选择一个后端启动

**Java 版**需要 JDK 21 或更高版本。可以用 IDEA 打开 `backend_java`，运行 [TakeAwayApplication.java](backend_java/src/main/java/com/takeaway/TakeAwayApplication.java)，也可以在 PowerShell 中执行：

```powershell
cd backend_java
.\mvnw.cmd spring-boot:run
```

Java 版还会读取 `backend_java/.env`，同名配置会覆盖 `backend/.env` 中的值。可以参考 [.env.example](backend_java/.env.example) 设置 `JWT_SECRET`。留空时每次重启需要重新登录。

**Python 版**在已激活的 Python 虚拟环境中执行：

```powershell
cd backend
python -m pip install fastapi uvicorn python-multipart sqlalchemy sqlalchemy-serializer pymysql cryptography python-dotenv bcrypt PyJWT requests aiosqlite langchain langchain-deepseek langgraph-checkpoint-sqlite
python app.py
```

两个后端默认都使用 `8000` 端口。启动后访问 [菜品接口](http://localhost:8000/dish) 可以检查数据库连接。切换后端时先停止原服务，再重新登录。

### 3. 启动前端

安装 Node.js 后，在另一个终端执行：

```powershell
cd frontend
npm ci
npm run dev
```

打开终端显示的地址，通常是 [http://localhost:5173](http://localhost:5173)。Vite 已配置接口和图片代理，切换后端无需修改前端代码。

## Java 后端测试

```powershell
cd backend_java
.\mvnw.cmd test
```

默认测试使用 H2 内存数据库和模拟的 AI 服务，不会修改本地 MySQL 数据。设置环境变量 `MYSQL_SMOKE_TEST=true` 后运行测试，还会检查本地数据库和图片能否正常读取。

项目用于本地开发，用户列表目前允许匿名访问。请使用测试数据，不要将真实密码或 API 密钥提交到仓库。
