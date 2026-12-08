from dataclasses import dataclass, field
from typing import Any
from uuid import uuid4


@dataclass
class PendingRequest:
    req_id: str
    kind: str
    user_id: int
    data: dict[str, Any]
    admin_chat_id: int | None = None
    admin_message_ids: list[int] = field(default_factory=list)


_PENDING: dict[str, PendingRequest] = {}


def create_request(kind: str, user_id: int, data: dict[str, Any]) -> PendingRequest:
    req_id = uuid4().hex[:8].upper()
    item = PendingRequest(req_id=req_id, kind=kind, user_id=user_id, data=data)
    _PENDING[req_id] = item
    return item


def get_request(req_id: str) -> PendingRequest | None:
    return _PENDING.get(req_id)


def pop_request(req_id: str) -> PendingRequest | None:
    return _PENDING.pop(req_id, None)
