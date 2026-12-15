import math
from dataclasses import dataclass
from typing import Annotated, Generic, TypeVar

from fastapi import Depends, Query
from pydantic import BaseModel
from sqlalchemy import Select, func, select
from sqlalchemy.orm import Session

T = TypeVar("T")


@dataclass
class PaginationParams:
    page: int
    size: int


def get_pagination(
    page: int = Query(1, ge=1, description="Numéro de page"),
    size: int = Query(10, ge=1, le=100, description="Éléments par page"),
) -> PaginationParams:
    return PaginationParams(page=page, size=size)



Pagination = Annotated[PaginationParams, Depends(get_pagination)]


class Page(BaseModel, Generic[T]):
    items: list[T]
    total: int
    page: int
    size: int
    pages: int


def paginate(db: Session, stmt: Select, params: PaginationParams) -> tuple[list, int]:
    total = db.scalar(select(func.count()).select_from(stmt.order_by(None).subquery())) or 0
    items = db.scalars(stmt.limit(params.size).offset((params.page - 1) * params.size)).all()
    return list(items), total


def build_page(items: list, total: int, params: PaginationParams) -> Page:
    return Page(
        items=items,
        total=total,
        page=params.page,
        size=params.size,
        pages=math.ceil(total / params.size),
    )


def apply_sort(stmt: Select, model, sort_by: str, order: str) -> Select:
    column = getattr(model, sort_by)
    return stmt.order_by(column.desc() if order == "desc" else column.asc())