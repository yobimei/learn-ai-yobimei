from datetime import datetime
from typing import Optional

from fastapi import Depends, FastAPI, HTTPException, Query
from fastapi.encoders import jsonable_encoder
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from sqlalchemy import literal, or_
from sqlalchemy.orm import Session
from starlette.exceptions import HTTPException as StarletteHTTPException

import models
import schemas
from database import Base, engine, get_db

# 建表
Base.metadata.create_all(bind=engine)

app = FastAPI(title="TODO LIST API", version="1.0.0")

# ---------------- CORS ----------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ---------------- 统一异常响应 ----------------
@app.exception_handler(StarletteHTTPException)
async def http_exception_handler(request, exc: StarletteHTTPException):
    return JSONResponse(
        status_code=exc.status_code,
        content={"code": exc.status_code, "message": str(exc.detail), "data": None},
    )


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request, exc: RequestValidationError):
    return JSONResponse(
        status_code=422,
        content={
            "code": 422,
            "message": "参数校验失败",
            "data": jsonable_encoder(exc.errors()),
        },
    )


# ---------------- 工具函数 ----------------
def success(data=None, message: str = "success"):
    """统一成功响应结构"""
    return {"code": 0, "message": message, "data": data}


def parse_tags(tags_str: Optional[str]):
    """数据库中的 '学习,紧急' -> ['学习', '紧急']"""
    if not tags_str:
        return []
    return [t.strip() for t in tags_str.split(",") if t.strip()]


def join_tags(tags):
    """['学习', '紧急'] -> '学习,紧急'（去空、去重）"""
    if not tags:
        return None
    cleaned = []
    for t in tags:
        t = (t or "").strip()
        if t and t not in cleaned:
            cleaned.append(t)
    return ",".join(cleaned) if cleaned else None


def serialize(todo: models.Todo) -> dict:
    """ORM 对象 -> JSON 可序列化字典"""
    return {
        "id": todo.id,
        "title": todo.title,
        "description": todo.description,
        "completed": bool(todo.completed),
        "tags": parse_tags(todo.tags),
        "created_at": todo.created_at.isoformat() if todo.created_at else None,
        "updated_at": todo.updated_at.isoformat() if todo.updated_at else None,
    }


def paginate(query, page: int, size: int) -> dict:
    """统一分页结构：{total, page, size, items}"""
    total = query.count()
    items = query.offset((page - 1) * size).limit(size).all()
    return {
        "total": total,
        "page": page,
        "size": size,
        "items": [serialize(i) for i in items],
    }


def get_todo_or_404(db: Session, todo_id: int) -> models.Todo:
    """按 id 取未删除的记录，不存在或已逻辑删除 -> 404"""
    todo = (
        db.query(models.Todo)
        .filter(models.Todo.id == todo_id, models.Todo.is_deleted == False)  # noqa: E712
        .first()
    )
    if todo is None:
        raise HTTPException(status_code=404, detail="待办不存在或已被删除")
    return todo


def active_query(db: Session):
    """所有未逻辑删除的待办"""
    return db.query(models.Todo).filter(models.Todo.is_deleted == False)  # noqa: E712


# ============================================================
# 1. 创建
# ============================================================
@app.post("/api/todos", summary="创建待办")
def create_todo(payload: schemas.TodoCreate, db: Session = Depends(get_db)):
    title = (payload.title or "").strip()
    if not title:
        raise HTTPException(status_code=400, detail="title 不能为空")

    todo = models.Todo(
        title=title,
        description=payload.description,
        tags=join_tags(payload.tags),
        completed=False,
        is_deleted=False,
    )
    db.add(todo)
    db.commit()
    db.refresh(todo)
    return success(serialize(todo), "创建成功")


# ============================================================
# 2. 分页查询（按状态）
# ============================================================
@app.get("/api/todos", summary="分页查询待办")
def list_todos(
    status: str = Query("all", description="all | pending | completed"),
    page: int = Query(1, ge=1),
    size: int = Query(10, ge=1, le=100),
    db: Session = Depends(get_db),
):
    if status not in ("all", "pending", "completed"):
        raise HTTPException(status_code=400, detail="status 只能是 all / pending / completed")

    query = active_query(db)
    if status == "completed":
        query = query.filter(models.Todo.completed == True)  # noqa: E712
    elif status == "pending":
        query = query.filter(models.Todo.completed == False)  # noqa: E712

    query = query.order_by(models.Todo.id.desc())
    return success(paginate(query, page, size), "查询成功")


# ============================================================
# 3. 关键字搜索（title / description）
# ============================================================
@app.get("/api/todos/search", summary="关键字搜索")
def search_todos(
    keyword: str = Query("", description="搜索关键字"),
    page: int = Query(1, ge=1),
    size: int = Query(10, ge=1, le=100),
    db: Session = Depends(get_db),
):
    query = active_query(db)
    kw = (keyword or "").strip()
    if kw:
        like = f"%{kw}%"
        query = query.filter(
            or_(
                models.Todo.title.like(like),
                models.Todo.description.like(like),
            )
        )

    query = query.order_by(models.Todo.id.desc())
    return success(paginate(query, page, size), "搜索成功")


# ============================================================
# 5. 按标签筛选（注意：必须放在 /{id} 路由之前）
# ============================================================
@app.get("/api/todos/by-tag/{tag}", summary="按标签筛选")
def list_by_tag(
    tag: str,
    page: int = Query(1, ge=1),
    size: int = Query(10, ge=1, le=100),
    db: Session = Depends(get_db),
):
    tag = (tag or "").strip()
    if not tag:
        raise HTTPException(status_code=400, detail="tag 不能为空")

    # 把 tags 前后拼上逗号再匹配，避免 "学" 误命中 "学习"
    tag_condition = (
        literal(",").concat(models.Todo.tags).concat(",").like(f"%,{tag},%")
    )

    query = active_query(db).filter(tag_condition).order_by(models.Todo.id.desc())
    return success(paginate(query, page, size), "查询成功")


# ============================================================
# 9. 批量设为已完成（必须放在 /{id}/complete 之前）
# ============================================================
@app.patch("/api/todos/batch/complete", summary="全部设为已完成")
def batch_complete(db: Session = Depends(get_db)):
    count = (
        active_query(db)
        .filter(models.Todo.completed == False)  # noqa: E712
        .update(
            {models.Todo.completed: True, models.Todo.updated_at: datetime.now()},
            synchronize_session=False,
        )
    )
    db.commit()
    return success({"updated": count}, "全部设为已完成")


# ============================================================
# 10. 批量设为待办
# ============================================================
@app.patch("/api/todos/batch/pending", summary="全部设为待办")
def batch_pending(db: Session = Depends(get_db)):
    count = (
        active_query(db)
        .filter(models.Todo.completed == True)  # noqa: E712
        .update(
            {models.Todo.completed: False, models.Todo.updated_at: datetime.now()},
            synchronize_session=False,
        )
    )
    db.commit()
    return success({"updated": count}, "全部设为待办")


# ============================================================
# 12. 批量逻辑删除（必须放在 DELETE /{id} 之前）
# ============================================================
@app.delete("/api/todos/batch", summary="批量逻辑删除")
def batch_delete(
    status: str = Query("all", description="completed | pending | all"),
    db: Session = Depends(get_db),
):
    if status not in ("all", "completed", "pending"):
        raise HTTPException(status_code=400, detail="status 只能是 completed / pending / all")

    query = active_query(db)
    if status == "completed":
        query = query.filter(models.Todo.completed == True)  # noqa: E712
    elif status == "pending":
        query = query.filter(models.Todo.completed == False)  # noqa: E712

    count = query.update(
        {models.Todo.is_deleted: True, models.Todo.updated_at: datetime.now()},
        synchronize_session=False,
    )
    db.commit()
    return success({"deleted": count}, "批量删除成功")


# ============================================================
# 4. 按 id 查询
# ============================================================
@app.get("/api/todos/{todo_id}", summary="按 id 查询待办")
def get_todo(todo_id: int, db: Session = Depends(get_db)):
    todo = get_todo_or_404(db, todo_id)
    return success(serialize(todo), "查询成功")


# ============================================================
# 6. 单条设为已完成
# ============================================================
@app.patch("/api/todos/{todo_id}/complete", summary="单条设为已完成")
def complete_todo(todo_id: int, db: Session = Depends(get_db)):
    todo = get_todo_or_404(db, todo_id)
    todo.completed = True
    todo.updated_at = datetime.now()
    db.commit()
    db.refresh(todo)
    return success(serialize(todo), "已设为已完成")


# ============================================================
# 7. 单条设为待办
# ============================================================
@app.patch("/api/todos/{todo_id}/pending", summary="单条设为待办")
def pending_todo(todo_id: int, db: Session = Depends(get_db)):
    todo = get_todo_or_404(db, todo_id)
    todo.completed = False
    todo.updated_at = datetime.now()
    db.commit()
    db.refresh(todo)
    return success(serialize(todo), "已设为待办")


# ============================================================
# 8. 修改标签
# ============================================================
@app.patch("/api/todos/{todo_id}/tags", summary="修改标签")
def update_tags(
    todo_id: int,
    payload: schemas.TodoTagsUpdate,
    db: Session = Depends(get_db),
):
    todo = get_todo_or_404(db, todo_id)
    todo.tags = join_tags(payload.tags)
    todo.updated_at = datetime.now()
    db.commit()
    db.refresh(todo)
    return success(serialize(todo), "标签更新成功")


# ============================================================
# 11. 逻辑删除单条
# ============================================================
@app.delete("/api/todos/{todo_id}", summary="逻辑删除单条")
def delete_todo(todo_id: int, db: Session = Depends(get_db)):
    todo = get_todo_or_404(db, todo_id)
    todo.is_deleted = True
    todo.updated_at = datetime.now()
    db.commit()
    db.refresh(todo)
    return success({"id": todo.id}, "删除成功")


# ---------------- 健康检查 ----------------
@app.get("/api/health", include_in_schema=False)
def health():
    return success({"status": "ok"}, "服务正常")