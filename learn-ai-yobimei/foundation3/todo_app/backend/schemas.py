from typing import List, Optional

from pydantic import BaseModel, Field


class TodoCreate(BaseModel):
    """POST /api/todos 请求体"""

    title: str = Field(..., min_length=1, description="标题，非空")
    description: Optional[str] = Field(None, description="描述，可为空")
    tags: Optional[List[str]] = Field(None, description="标签数组，如 ['学习','紧急']")


class TodoTagsUpdate(BaseModel):
    """PATCH /api/todos/{id}/tags 请求体"""

    tags: List[str] = Field(default_factory=list, description="标签数组")