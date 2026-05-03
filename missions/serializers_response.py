from __future__ import annotations

from django_bolt.serializers import Serializer


class ExampleAPIResponse(Serializer):
    status: str
    message: str
    docs_url: str
    endpoints: list[str]


class MissionResponse(Serializer):
    id: int
    name: str
    status: str
    launch_date: str | None = None
    description: str = ""


class MissionListResponse(Serializer):
    missions: list[MissionResponse]
    count: int


class MissionCreatedResponse(Serializer):
    id: int
    name: str
    status: str
    message: str
