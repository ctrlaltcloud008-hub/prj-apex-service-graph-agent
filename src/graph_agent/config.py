"""Application configuration using pydantic_settings.

Defines the Settings class that loads environment variables
for GCP Vertex AI project, location, and model name.
"""

import pydantic_settings


class Settings(pydantic_settings.BaseSettings):
    """Configuration for GCP Vertex AI connection.

    Attributes:
        project_id: GCP project ID.
        location: GCP region for Vertex AI.
        model_name: Vertex AI model name to use.
    """

    GOOGLE_CLOUD_PROJECT: str
    GOOGLE_CLOUD_LOCATION: str
    MODEL_NAME: str
