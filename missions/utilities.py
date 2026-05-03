from __future__ import annotations

from .models import Mission
from .serializers_response import MissionResponse


def serialize_mission(mission: Mission) -> MissionResponse:
    return MissionResponse(
        id=mission.id,
        name=mission.name,
        status=mission.status,
        launch_date=mission.launch_date.isoformat() if mission.launch_date else None,
        description=mission.description,
    )
