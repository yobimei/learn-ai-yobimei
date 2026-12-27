# README

## 项目简介

Todo List 待办管理系统，采用 FastAPI + Vue3（Vite）前后端分离架构。
功能：新增待办、关键词+状态筛选查询、切换完成状态、删除待办。

## 环境与依赖

### 后端（FastAPI）

- Python 版本：3.10+
- 主要包：`fastapi`、`uvicorn`、`pydantic` 等
- 启动命令（后端目录）：

```bash
uvicorn main:app --reload
```

- 后端地址：`http://127.0.0.1:8000`
- 接口文档：`http://127.0.0.1:8000/docs`

### 前端（Vue3 + Vite + Axios）

- Node.js：18+
- 安装依赖：

```bash
npm install
```

- 启动前端：

```bash
npm run dev
```

- 前端访问地址：`http://localhost:5173`

## 项目目录结构

```txt
todo_app/
├── backend/          # FastAPI 后端
├── frontend/         # Vue 前端
│   └── src/
│       ├── App.vue   # 主页面组件
│       └── api.js    # 接口请求封装
└── README.md
```

## 功能说明

1. **添加待办**：填写标题、描述、标签（逗号分隔）创建新任务
2. **查询筛选**：支持关键词搜索，按全部 / 未完成 / 已完成筛选
3. **状态切换**：完成 ↔ 未完成，调用后端 `/complete`、`/pending` 接口
4. **删除待办**：删除一条待办

## 接口说明（核心）

- `GET /api/todos`：分页、关键词、状态筛选获取待办列表
- `POST /api/todos`：新建待办
- `PATCH /api/todos/{id}/complete`：标记为已完成
- `PATCH /api/todos/{id}/pending`：标记为未完成
- `DELETE /api/todos/{id}`：删除待办

## 部署 & 运行步骤

1. 启动后端：进入 backend 文件夹，运行 `uvicorn main:app --reload`，确认 8000 端口正常
2. 启动前端：进入 frontend，`npm install` → `npm run dev`
3. 浏览器打开 `http://localhost:5173` 测试全部功能

## 开发踩坑记录

1. **初始状态切换 404 问题**
问题：前端原来调用不存在的 `/toggle` 接口，后端只提供 `/complete`、`/pending`。
解决：修改 `api.js` 的 `toggleTodo`，根据当前完成状态动态选择接口地址；同时修改模板传整个 todo 对象，而不是只传 id。

2. **请求跑到前端 5173 端口，没有转发后端**
问题：没有正确配置代理 / axios baseURL。
解决：在 `api.js` 的 axios 实例配置 `baseURL: "http://127.0.0.1:8000"`。

3. **变量重复定义报错 `Cannot redeclare toggleTodo`**
问题：api.js 保留了旧版 toggleTodo，重复声明。
解决：删除旧的函数定义，只保留新版。

4. **字段名不一致风险**
注意前后端字段统一（`completed` / `is_completed`），否则判断状态会异常。

## 注意事项

- 运行项目前，保证后端服务优先启动
- 跨域：开发阶段后端开启跨域，或者前端配置代理
- 代码提交：每次功能修复、新增都写清晰 commit 信息，同步推送到 GitHub
