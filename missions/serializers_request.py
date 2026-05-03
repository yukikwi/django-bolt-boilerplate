from __future__ import annotations

from datetime import datetime
from typing import Annotated, Literal

from msgspec import Meta

from django_bolt.serializers import Serializer, field_validator


class MissionFilters(Serializer):
    status: Literal["planned", "active", "completed", "aborted"] | None = None
    limit: Annotated[int, Meta(ge=1, le=100)] = 20


class CreateMission(Serializer):
    name: Annotated[str, Meta(min_length=1, max_length=100)]
    description: Annotated[str, Meta(max_length=500)] = ""
    launch_date: datetime | None = None

    @field_validator("name")
    def validate_name(cls, value: str) -> str:
        if value.lower().startswith("test"):
            raise ValueError("Mission name cannot start with 'test'")
        return value
