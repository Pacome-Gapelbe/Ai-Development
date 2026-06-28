from .base import BaseConfig 
class ProductionConfig(BaseConfig): 
    """Production-specific settings""" 
    # Use best models in production
    DEFAULT_MODEL = "qwen/qwen3.6-27b"  # For Gemini
    

    FALLBACK_MODEL = "gpt-4o-mini"  # Fallback for errors
    # Higher limits for real usage
    MAX_TOKENS = 2000
    MAX_CONTEXT_LENGTH = 8000
    # Cache with appropriate TTL
    ENABLE_CACHE = True
    CACHE_TTL = 300  # 5 minutes
    # Production logging
    LOG_LEVEL = "INFO"
    LOG_RESPONSE_CONTENT = False  # Don't log sensitive content
    # Higher limits but with monitoring
    MAX_REQUESTS_PER_MINUTE = 100
    MAX_COST_PER_REQUEST = 1.00