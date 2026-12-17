import time
import requests
from typing import Optional
from config.settings import settings
from utils.logger import logger

class YandexGPTClient:
    def __init__(self):
        self.api_url = "https://llm.api.cloud.yandex.net/foundationModels/v1/completion"
        self.max_retries = 3
        self.retry_delay = 1  # seconds
        
    def _call_mock_llm(self, system_prompt: str, user_prompt: str, temperature: float, max_tokens: int) -> str:
        """Mock LLM response for testing without real API"""
        logger.info("Using MOCK LLM (no real API credentials)")
        time.sleep(0.5)  # Simulate API delay
        
        # Extract text from user prompt
        text_to_summarize = user_prompt.split("Суммаризируй следующий текст:\n\n")[-1]
        
        # Simple mock summarization
        sentences = text_to_summarize.split('.')
        if len(sentences) > 3:
            summary = '. '.join(sentences[:3]) + '.'
        else:
            summary = text_to_summarize[:200] + "..." if len(text_to_summarize) > 200 else text_to_summarize
        
        return f"[MOCK] Краткое содержание:\n\n{summary}"
    
    def _call_real_llm(self, system_prompt: str, user_prompt: str, temperature: float, max_tokens: int) -> str:
        """Call real YandexGPT API"""
        headers = {
            'Authorization': f'Bearer {settings.YANDEX_GPT_IAM_TOKEN}',
            'Content-Type': 'application/json'
        }
        
        payload = {
            "modelUri": f"gpt://{settings.YANDEX_GPT_FOLDER_ID}/{settings.LLM_MODEL}",
            "completionOptions": {
                "stream": False,
                "temperature": temperature,
                "maxTokens": max_tokens
            },
            "messages": [
                {
                    "role": "system",
                    "text": system_prompt
                },
                {
                    "role": "user",
                    "text": user_prompt
                }
            ]
        }
        
        response = requests.post(
            self.api_url,
            headers=headers,
            json=payload,
            timeout=settings.LLM_TIMEOUT
        )
        
        response.raise_for_status()
        result = response.json()
        
        return result['result']['alternatives'][0]['message']['text']
    
    def call_llm(self, system_prompt: str, user_prompt: str, temperature: Optional[float] = None, max_tokens: Optional[int] = None) -> str:
        """Call LLM with retry logic and fallback"""
        if temperature is None:
            temperature = settings.LLM_TEMPERATURE
        if max_tokens is None:
            max_tokens = settings.LLM_MAX_TOKENS
        
        # Use mock if no credentials
        if settings.USE_MOCK_LLM:
            return self._call_mock_llm(system_prompt, user_prompt, temperature, max_tokens)
        
        # Real API call with retries
        for attempt in range(self.max_retries):
            try:
                logger.info(f"LLM API call attempt {attempt + 1}/{self.max_retries}")
                response = self._call_real_llm(system_prompt, user_prompt, temperature, max_tokens)
                logger.info("LLM API call successful")
                return response
                
            except requests.exceptions.Timeout:
                logger.warning(f"LLM API timeout on attempt {attempt + 1}")
                if attempt < self.max_retries - 1:
                    time.sleep(self.retry_delay * (2 ** attempt))  # Exponential backoff
                continue
                
            except requests.exceptions.RequestException as e:
                logger.error(f"LLM API error on attempt {attempt + 1}: {str(e)}")
                if attempt < self.max_retries - 1:
                    time.sleep(self.retry_delay * (2 ** attempt))
                continue
        
        # Fallback
        logger.error("LLM API failed after all retries, using fallback")
        return "Сервис временно недоступен, попробуйте позже."