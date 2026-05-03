"""Background tasks for the missions app."""

from celery import shared_task

from .models import Mission


@shared_task
def count_missions() -> int:
    """Return the number of missions in the database."""
    return Mission.objects.count()


@shared_task
def mark_mission_status(mission_id: int, status: str) -> dict[str, str | int]:
    """Update a mission status asynchronously."""
    mission = Mission.objects.get(id=mission_id)
    mission.status = status
    mission.save(update_fields=["status"])
    return {
        "id": mission.id,
        "name": mission.name,
        "status": mission.status,
    }
