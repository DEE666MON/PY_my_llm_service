import time
from llm.prompts import PromptBuilder
from llm.yandex_gpt import YandexGPTClient
from cache.memory_cache import MemoryCache
from config.settings import settings
from utils.logger import logger

class SummarizationService:
    def __init__(self):
        self.llm_client = YandexGPTClient()
        self.cache = MemoryCache(ttl_seconds=settings.CACHE_TTL_SECONDS)
    
    def summarize(self, text: str) -> dict:
        """Summarize text using LLM"""
        start_time = time.time()
        
        # Build prompt
        prompts = PromptBuilder.build_summarization_prompt(text)
        system_prompt = prompts['system_prompt']
        user_prompt = prompts['user_prompt']
        
        logger.info("Processing summarization request", 
            extra={'extra_data': {'text_length': len(text)}})
        
        # Check cache
        cached_result = self.cache.get(
            text=text,
            model=settings.LLM_MODEL,
            temperature=settings.LLM_TEMPERATURE,
            system_prompt=system_prompt
        )
        
        if cached_result:
            return {
                'summary': cached_result,
                'from_cache': True,
                'processing_time': time.time() - start_time
            }
        
        # Call LLM
        summary = self.llm_client.call_llm(
            system_prompt=system_prompt,
            user_prompt=user_prompt
        )
        
        # Post-processing
        summary = self._post_process(summary)
        
        # Cache result
        self.cache.set(
            text=text,
            model=settings.LLM_MODEL,
            temperature=settings.LLM_TEMPERATURE,
            system_prompt=system_prompt,
            value=summary
        )
        
        processing_time = time.time() - start_time
        logger.info("Summarization completed", 
            extra={'extra_data': {'processing_time': round(processing_time, 3)}})
        
        return {
            'summary': summary,
            'from_cache': False,
            'processing_time': round(processing_time, 3)
        }
    
    def _post_process(self, text: str) -> str:
        """Post-process LLM response"""
        if not isinstance(text, str):
            return "Не удалось получить ответ от модели."
            
        text = text.strip()
        text = ' '.join(text.split())
        
        if not text:
            return "Не удалось получить ответ от модели."
        
        return text