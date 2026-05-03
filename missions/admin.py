from django.contrib import admin

from .models import Astronaut, Mission


@admin.register(Mission)
class MissionAdmin(admin.ModelAdmin):
    list_display = ("name", "status", "launch_date")
    list_filter = ("status",)
    search_fields = ("name", "description")


@admin.register(Astronaut)
class AstronautAdmin(admin.ModelAdmin):
    list_display = ("name", "role", "mission")
    list_filter = ("role",)
    search_fields = ("name", "role", "mission__name")
