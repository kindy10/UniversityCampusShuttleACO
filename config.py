
"""
Project configuration.

Loads environment variables from the project's .env file.
Sensitive credentials must never be hardcoded in source files.
"""

import os
from pathlib import Path

from dotenv import load_dotenv


# Find the project root and load its .env file.
PROJECT_ROOT = Path(__file__).resolve().parent
ENV_FILE = PROJECT_ROOT / ".env"

load_dotenv(dotenv_path=ENV_FILE)


def get_google_maps_api_key() -> str:
    """
    Retrieve the Google Maps API key securely.

    Returns:
        str: The API key stored in the GOOGLE_MAPS_API_KEY environment variable.

    Raises:
        RuntimeError: If the API key is missing or empty.
    """
    api_key = os.getenv("GOOGLE_MAPS_API_KEY")

    if not api_key:
        raise RuntimeError(
            "Google Maps API key not found. "
            "Check that GOOGLE_MAPS_API_KEY is configured in your .env file."
        )

    return api_key
