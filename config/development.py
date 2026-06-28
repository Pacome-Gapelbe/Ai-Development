
# config/development.py 
from .base import BaseConfig 
class DevelopmentConfig(BaseConfig): 
    """Development-specific settings""" 
    # Use cheaper models in development
    DEFAULT_MODEL = "qwen/qwen3.6-27b"  # For Groq
    GROQ_MODEL = "qwen/qwen3.6-27b"
    FALLBACK_MODEL = "gpt-4o-mini"
    # Conservative limits
    MAX_TOKENS = 3000
    MAX_CONTEXT_LENGTH = 5000
    # Aggressive caching to save costs
    ENABLE_CACHE = True
    CACHE_TTL = 3600  # 1 hour
    # Detailed logging for debugging
    LOG_LEVEL = "DEBUG"
    LOG_RESPONSE_CONTENT = True

    # Safety limits
    MAX_REQUESTS_PER_MINUTE = 20
    MAX_COST_PER_REQUEST = 0.10