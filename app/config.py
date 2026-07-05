from dotenv import load_dotenv
import os

# Load variables from the .env file in the project root
load_dotenv()


class Settings:
    OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
    OPENROUTER_BASE_URL = os.getenv("OPENROUTER_BASE_URL")
    MODEL_NAME = os.getenv("MODEL_NAME")


settings = Settings()

# Temporary debug prints
print("API KEY:", settings.OPENROUTER_API_KEY[:15] + "..." if settings.OPENROUTER_API_KEY else "NOT FOUND")
print("BASE URL:", settings.OPENROUTER_BASE_URL)
print("MODEL:", settings.MODEL_NAME)