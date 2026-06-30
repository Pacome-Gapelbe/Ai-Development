import os
from decimal import Decimal
from google import genai
from google.genai import types
from google.api_core.exceptions import GoogleAPIError
from openai import OpenAI
from groq import Groq, GroqError
from utils import UsageTracker, calculate_cost
import dotenv
from config import config

# Load environment variables from a .env file
dotenv.load_dotenv()

# Initialize the modern Google GenAI Client (looks for GEMINI_API_KEY env var)
client = genai.Client()
groq_client = Groq(api_key=os.getenv("GROQ_API_KEY"))
tracker = UsageTracker()


openai_client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def generate_openai_response(prompt: str):
    try:
        response = openai_client.chat.completions.create(
            model=config.CHATGPT_MODEL,
            messages=[{"role": "user", "content": prompt}],
            temperature=config.TEMPERATURE,
            max_tokens=config.MAX_TOKENS
        )
        
        # Access usage tokens from OpenAI's response structure
        prompt_tokens = response.usage.prompt_tokens
        completion_tokens = response.usage.completion_tokens
        
      
        call_cost = calculate_cost(prompt_tokens, completion_tokens)
        
        tracker.log_usage(
            provider="openai",
            model=config.CHATGPT_MODEL,
            tokens_in=prompt_tokens,
            tokens_out=completion_tokens,
            cost=call_cost
        )
        
        return response.choices[0].message.content
        
    except Exception as e:
        print(f"OpenAI API Error handled: {e}")
        raise

def generate_gemini_response(prompt: str):
    try:
        # Note: Google's standard content generation utilizes generate_content
        # For free tier, use models like gemini-2.5-flash
        response = client.models.generate_content(
            model=config.GEMINI_MODEL,
            contents=prompt,
            config=types.GenerateContentConfig(
                temperature=config.TEMPERATURE,
                max_output_tokens=config.MAX_TOKENS
            )
        )
        
        # Free Tier monitoring logic: Track token usage blocks to avoid Rate Limits (429)
        # Gemini provides usage metadata directly on the response object
        prompt_tokens = response.usage_metadata.prompt_token_count
        completion_tokens = response.usage_metadata.candidates_token_count
        
        # Log cost as 0.00 since it's the free tier, but keep tracking token throughput
        tracker.log_usage(
            provider="google",
            model=config.GEMINI_MODEL,
            tokens_in=prompt_tokens,
            tokens_out=completion_tokens,
            cost=Decimal("0.0000") 
        )
        
        return response.text
        
    except GoogleAPIError as e:
        print(f"Gemini API Error handled: {e}")
        raise


def calculate_groq_cost(model_name: str, prompt_toks: int, completion_toks: int) -> Decimal:
    """Calculates active Groq operational fees based on selected model"""
    # Example rates for Qwen 3.6 27B (Verify current live pricing sheets on Groq console)
    if "qwen/qwen3.6-27b" in model_name:
        cost_in = Decimal("0.00059")  # Cost per 1k input tokens
        cost_out = Decimal("0.00079") # Cost per 1k output tokens
    else:
        # Default fallback pricing block (e.g., smaller models)
        cost_in = Decimal("0.00010")
        cost_out = Decimal("0.00020")
        
    return (Decimal(prompt_toks) / 1000 * cost_in + 
            Decimal(completion_toks) / 1000 * cost_out).quantize(Decimal("0.000001"))

def generate_groq_response(prompt: str):  
    
    try:
        response = groq_client.chat.completions.create(
            model=config.DEFAULT_MODEL,
            messages=[{"role": "user", "content": prompt}],
            temperature=config.TEMPERATURE,
        )
        
        # Access usage tokens similarly to OpenAI's payload structure
        prompt_tokens = response.usage.prompt_tokens
        completion_tokens = response.usage.completion_tokens
        
        call_cost = calculate_groq_cost(config.DEFAULT_MODEL, prompt_tokens, completion_tokens)
        
        tracker.log_usage(
            provider="groq",
            model=config.DEFAULT_MODEL,
            tokens_in=prompt_tokens,
            tokens_out=completion_tokens,
            cost=call_cost
        )
        
        return response.choices[0].message.content
        
    except GroqError as e:
        print(f"Groq runtime exception caught: {e}")
        raise

if __name__ == "__main__":
    # Example usage
    if os.getenv("ENVIRONMENT") == "development":
        print("Running in Development Mode")
        prompt = "Explain what an API is in simple terms."
        
        print("=== Generating Gemini Response ===")
        gemini_response = generate_gemini_response(prompt)
        print("Gemini Response:", gemini_response)
    else:
        print("Running in Production Mode")
        prompt = "Explain what an API is in simple terms."
        print("\n=== Generating OpenAI Response ===")
        openai_response = generate_openai_response(prompt)
        print("OpenAI Response:", openai_response)