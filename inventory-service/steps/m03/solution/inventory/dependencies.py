from typing import Annotated

from fastapi import Depends, Path, Query, Request

from inventory.models import SKU_PATTERN
from inventory.repository import ProductRepository
from inventory.service import ProductService
from inventory.settings import Settings, get_settings

Sku = Annotated[str, Path(pattern=SKU_PATTERN)]


class Page:
    def __init__(self, settings: Annotated[Settings, Depends(get_settings)],
                 limit: Annotated[int | None, Query(ge=1, le=50)] = None,
                 offset: Annotated[int, Query(ge=0)] = 0):
        self.limit = limit or settings.page_size
        self.offset = offset


def get_repository(request: Request) -> ProductRepository:
    return request.app.state.repository


def get_service(repository: Annotated[ProductRepository, Depends(get_repository)]) -> ProductService:
    return ProductService(repository)


PageOptions = Annotated[Page, Depends()]
Service = Annotated[ProductService, Depends(get_service)]
