from django_bolt import BoltAPI
from django_bolt.openapi import OpenAPIConfig

api = BoltAPI(
    openapi_config=OpenAPIConfig(
        title="Django-Bolt Project",
        description="A uv-powered Django-Bolt starter API.",
        version="0.1.0",
    )
)