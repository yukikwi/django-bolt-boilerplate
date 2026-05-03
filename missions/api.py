from __future__ import annotations

from typing import Annotated

from django_bolt import BoltAPI
from django_bolt.exceptions import NotFound
from django_bolt.openapi import OpenAPIConfig
from django_bolt.param_functions import Query
from django_bolt.views import APIView

from .models import Mission
from .serializers_request import CreateMission, MissionFilters
from .serializers_response import (
    ExampleAPIResponse,
    MissionCreatedResponse,
    MissionListResponse,
)
from .utilities import serialize_mission


api = BoltAPI(
    prefix="/api/missions",
)


@api.view("/status")
class ExampleAPIView(APIView):
    async def get(self, request) -> dict:
        return ExampleAPIResponse(
            status="operational",
            message="Mission Control Online",
            docs_url="/api/missions/schema/scalar",
            endpoints=[
                "GET /api/missions/status",
                "GET /api/missions",
                "POST /api/missions",
                "GET /api/missions/detail/{mission_id}",
            ],
        ).dump()


@api.view("")
class MissionCollectionAPIView(APIView):
    async def get(
        self,
        request,
        filters: Annotated[MissionFilters, Query()] = MissionFilters(),
    ) -> dict:
        queryset = Mission.objects.all().order_by("id")
        if filters.status:
            queryset = queryset.filter(status=filters.status)

        missions = []
        async for mission in queryset[: filters.limit]:
            missions.append(serialize_mission(mission))
        return MissionListResponse(missions=missions, count=len(missions)).dump()

    async def post(self, request, mission: CreateMission) -> dict:
        created = await Mission.objects.acreate(
            name=mission.name,
            description=mission.description,
            launch_date=mission.launch_date,
            status="planned",
        )
        return MissionCreatedResponse(
            id=created.id,
            name=created.name,
            status=created.status,
            message="Mission created successfully",
        ).dump()


@api.view("/detail/{mission_id}")
class MissionDetailAPIView(APIView):
    async def get(self, request, mission_id: int) -> dict:
        try:
            mission = await Mission.objects.aget(id=mission_id)
        except Mission.DoesNotExist as exc:
            raise NotFound(detail=f"Mission {mission_id} not found") from exc

        return serialize_mission(mission).dump()
