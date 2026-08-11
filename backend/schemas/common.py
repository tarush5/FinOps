from pydantic import BaseModel
from typing import List, Any, Optional

class PaginatedResponse(BaseModel):
    items: List[Any]
    total: int
    page: int
    size: int

class SearchQuery(BaseModel):
    q: str
    entity_type: Optional[str] = None

class StatusUpdate(BaseModel):
    status: str
    notes: Optional[str] = None

class BulkActionRequest(BaseModel):
    ids: List[str]
    action: str
