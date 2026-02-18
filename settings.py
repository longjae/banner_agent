from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application configuration."""

    GOOGLE_PROJECT_ID: str = "your-project-id"
    GOOGLE_LOCATION: str = "us-central1"
    GOOGLE_APPLICATION_CREDENTIALS: str = "./gcp_key.json"

    # Paths
    ASSETS_DIR: str = "assets"
    OUTPUT_DIR: str = "outputs"

    def get_credentials(self):
        from google.oauth2 import service_account
        import os

        if os.path.exists(self.GOOGLE_APPLICATION_CREDENTIALS):
            return service_account.Credentials.from_service_account_file(
                self.GOOGLE_APPLICATION_CREDENTIALS,
                scopes=["https://www.googleapis.com/auth/cloud-platform"],
            )
        return None

    class Config:
        env_file = ".env"


settings = Settings()
