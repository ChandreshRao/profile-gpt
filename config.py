"""
Configuration module for loading environment variables and settings
"""
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv(override=True)


class Config:
    """Central configuration class for the application"""
    
    # OpenAI Configuration
    OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")

    # Github marketplace token for Azure OpenAI
    GITHUB_TOKEN = os.getenv("GITHUB_TOKEN", "")
    GITHUB_AZURE_BASE_URL = os.getenv("GITHUB_AZURE_BASE_URL", "https://models.inference.ai.azure.com/")
    
    # Pushover Notification Configuration
    PUSHOVER_URL = os.getenv("PUSHOVER_URL", "https://api.pushover.net/1/messages.json")
    PUSHOVER_TOKEN = os.getenv("PUSHOVER_TOKEN", "")
    PUSHOVER_USER = os.getenv("PUSHOVER_USER", "")
    PUSHOVER_ENABLED = PUSHOVER_TOKEN and PUSHOVER_USER

    # Remote URL Configuration (Direct Links)
    LINKEDIN_PDF_URL = os.getenv("LINKEDIN_PDF_URL", "")
    SUMMARY_TEXT_URL = os.getenv("SUMMARY_TEXT_URL", "")

    # Profile Configuration
    PROFILE_NAME = os.getenv("PROFILE_NAME", "Chandresh Rao")
    
    # Gradio Configuration
    GRADIO_PORT = int(os.getenv("GRADIO_PORT", 7860))
    GRADIO_SHARE = os.getenv("GRADIO_SHARE", "false").lower() == "true"

    @staticmethod
    def validate():
        """Validate that required configuration is set"""
        if not Config.LINKEDIN_PDF_URL:
            raise ValueError("Missing LINKEDIN_PDF_URL environment variable")
        if not Config.SUMMARY_TEXT_URL:
            raise ValueError("Missing SUMMARY_TEXT_URL environment variable")
        
        # Validate that URLs are properly formatted
        for url in [Config.LINKEDIN_PDF_URL, Config.SUMMARY_TEXT_URL]:
            if not url.startswith(("http://", "https://")):
                raise ValueError(f"Invalid URL format (must start with http:// or https://): {url}")