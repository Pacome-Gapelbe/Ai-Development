# AI Engineering Day 1 Project

A Python application for working with multiple LLM providers (Google Gemini and Groq) with built-in usage tracking and cost monitoring.

## Features

- 🤖 **Multi-LLM Support**: Integrate with Google Gemini and Groq APIs
- 📊 **Usage Tracking**: Monitor API usage and token consumption
- 💰 **Cost Management**: Track expenses across different LLM providers
- ⚙️ **Environment Configuration**: Easy setup with environment-based config
- 📝 **Jupyter Notebooks**: Included notebook for experimentation

## Project Structure

```
ai-engineering-day1/
├── main.py                 # Main application entry point
├── utils.py               # Utility functions (UsageTracker, cost calculation)
├── config/                # Configuration management
│   ├── __init__.py
│   ├── base.py           # Base configuration
│   ├── development.py    # Development settings
│   └── production.py     # Production settings
├── docs/                 # Documentation
├── usage_data/           # API usage logs (JSONL format)
├── Experiement.ipynb     # Jupyter notebook for exploration
└── aienv/                # Python virtual environment
```

## Prerequisites

- Python 3.12+
- Virtual environment (included as `aienv/`)
- API keys for:
  - Google Gemini API (set `GEMINI_API_KEY`)
  - Groq API (set `GROQ_API_KEY`)

## Setup

1. **Activate the Virtual Environment**:

   ```bash
   source aienv/bin/activate
   ```

2. **Set Up Environment Variables**:
   Create a `.env` file in the project root:

   ```
   GEMINI_API_KEY=your_google_api_key
   GROQ_API_KEY=your_groq_api_key
   ENVIRONMENT=development
   ```

3. **Install Dependencies** (if needed):
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Basic Usage

```python
from main import generate_gemini_response

# Generate a response using Gemini
response = generate_gemini_response("What is AI?")
print(response)
```

### Track API Usage

```python
from utils import UsageTracker

tracker = UsageTracker()

# View monthly total cost
total = tracker.get_monthly_total()
print(f"Monthly cost: ${total:.4f}")
```

## Configuration

Configuration is managed through the `config/` module:

- **Base Config**: Default settings in `base.py`
- **Development**: Development-specific settings in `development.py`
- **Production**: Production-specific settings in `production.py`

Set `ENVIRONMENT` in your `.env` file to switch between configurations.

## API Usage Logging

API usage is automatically logged to `usage_data/{YYYY-MM}_usage.jsonl`. Each entry contains:

- Timestamp
- Provider (google/groq)
- Model used
- Input/output tokens
- Cost
- Environment

## Development

For experimentation and testing, use the included Jupyter notebook:

```bash
jupyter notebook Experiement.ipynb
```

## Available Models

- **Google Gemini**: `gemini-2.5-flash` (free tier)
- **Groq**: Check configuration for available models

## Notes

- Free tier monitoring is implemented to avoid rate limiting (429 errors)
- Token usage is tracked even for free tier services
- Cost tracking includes metadata for analysis and optimization

## License

Proprietary - AI Engineering Project

## Support

For issues or questions, refer to the documentation in the `docs/` directory.
