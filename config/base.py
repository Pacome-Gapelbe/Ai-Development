class BaseConfig:
    """Shared configuration for all environments"""
    # API Settings
    API_TIMEOUT = 30  # seconds

    MAX_RETRIES = 3 
    RETRY_DELAY = 1  # seconds 
    # Model Settings 
    TEMPERATURE = 0.7 
    TOP_P = 1.0 
    FREQUENCY_PENALTY = 0.0 
    PRESENCE_PENALTY = 0.0 
    # Provider-specific models
    CHATGPT_MODEL = "gpt-4o-mini"
    GEMINI_MODEL = "gemini-2.5-flash"
    GROQ_MODEL = "qwen/qwen3.6-27b"
    DEFAULT_MODEL = None  # Override in subclass 
    # Security 
    REQUIRE_API_KEYS = True 
    LOG_API_CALLS = True 

