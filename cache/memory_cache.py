import time
from typing import Any, Optional
from utils.logger import logger

class MemoryCache:
    def __init__(self, ttl_seconds: int = 600):
        self.cache = {}
        self.ttl = ttl_seconds
        logger.info(f"Memory cache initialized with TTL={ttl_seconds}s")
    
    def _generate_key(self, text: str, model: str, temperature: float, system_prompt: str) -> str:
        """Generate cache key based on request parameters"""
        return f"{hash(text)}:{model}:{temperature}:{hash(system_prompt)}"
    
    def get(self, text: str, model: str, temperature: float, system_prompt: str) -> Optional[Any]:
        key = self._generate_key(text, model, temperature, system_prompt)
        
        if key in self.cache:
            value, timestamp = self.cache[key]
            
            # Check if expired
            if time.time() - timestamp < self.ttl:
                logger.info("Cache HIT", extra={'extra_data': {'cache_key': key}})
                return value
            else:
                # Remove expired entry
                del self.cache[key]
                logger.info("Cache EXPIRED", extra={'extra_data': {'cache_key': key}})
        
        logger.info("Cache MISS", extra={'extra_data': {'cache_key': key}})
        return None
    
    def set(self, text: str, model: str, temperature: float, system_prompt: str, value: Any):
        key = self._generate_key(text, model, temperature, system_prompt)
        self.cache[key] = (value, time.time())
        logger.info("Cache SET", extra={'extra_data': {'cache_key': key}})
    
    def clear(self):
        self.cache.clear()
        logger.info("Cache cleared")