import os
import json
from datetime import datetime
from pathlib import Path
from decimal import Decimal

class UsageTracker:
    def __init__(self, storage_path="./usage_data"):
        self.storage_path = Path(storage_path)
        self.storage_path.mkdir(exist_ok=True)

    def log_usage(self, provider, model, tokens_in, tokens_out, cost):
        """Log API usage for monitoring and analysis"""
        log_file = self.storage_path / f"{datetime.now().strftime('%Y-%m')}_usage.jsonl"
        
        entry = {
            "timestamp": datetime.now().isoformat(),
            "provider": provider,
            "model": model,
            "tokens_in": tokens_in,
            "tokens_out": tokens_out,
            "cost": float(cost),
            "environment": os.getenv("ENVIRONMENT", "unknown")
        }
        
        with open(log_file, 'a') as f:
            f.write(json.dumps(entry) + '\n')
            
        print(f"[{provider}] {model}: ${cost:.4f} ({tokens_in + tokens_out} tokens)")

    def get_monthly_total(self, year_month=None):
        """Calculate total cost for a given month"""
        if not year_month:
            year_month = datetime.now().strftime('%Y-%m')
            
        log_file = self.storage_path / f"{year_month}_usage.jsonl"
        
        if not log_file.exists():
            return Decimal("0.0")
            
        total = Decimal("0.0")
        with open(log_file, 'r') as f:
            for line in f:
                entry = json.loads(line)
                total += Decimal(str(entry['cost']))
                
        return total

def calculate_cost(prompt_toks: int, completion_toks: int) -> Decimal:
    """Calculates call costs using baseline token parameters ($0.03/1k in, $0.06/1k out)"""
    COST_IN = Decimal("0.03")
    COST_OUT = Decimal("0.06")
    return (Decimal(prompt_toks) / 1000 * COST_IN + 
            Decimal(completion_toks) / 1000 * COST_OUT).quantize(Decimal("0.0001"))

def rotate_api_key(provider, old_key_name, new_key_name):
    """Stub pattern for zero-downtime key orchestration changes"""
    print(f"Rotating {provider} key from {old_key_name} to {new_key_name}")