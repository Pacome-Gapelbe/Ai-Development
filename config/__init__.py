import os
from dotenv import load_dotenv
from .development import DevelopmentConfig
from .production import ProductionConfig

load_dotenv()

env = os.getenv("ENVIRONMENT", "development").lower()

if env == "production":
    config = ProductionConfig()
else:
    config = DevelopmentConfig()