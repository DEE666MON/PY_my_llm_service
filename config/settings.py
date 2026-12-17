import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    # YandexGPT
    YANDEX_GPT_IAM_TOKEN = os.getenv('YANDEX_GPT_IAM_TOKEN', '')
    YANDEX_GPT_FOLDER_ID = os.getenv('YANDEX_GPT_FOLDER_ID', '')
    
    # Flask
    FLASK_DEBUG = os.getenv('FLASK_DEBUG', 'True') == 'True'
    FLASK_HOST = os.getenv('FLASK_HOST', '0.0.0.0')
    FLASK_PORT = int(os.getenv('FLASK_PORT', 5000))
    
    # LLM
    LLM_MODEL = os.getenv('LLM_MODEL', 'yandexgpt-lite')
    LLM_TEMPERATURE = float(os.getenv('LLM_TEMPERATURE', 0.6))
    LLM_MAX_TOKENS = int(os.getenv('LLM_MAX_TOKENS', 2000))
    LLM_TIMEOUT = int(os.getenv('LLM_TIMEOUT', 30))
    
    # Cache
    CACHE_TTL_SECONDS = int(os.getenv('CACHE_TTL_SECONDS', 600))
    
    # Mock mode (when no real API credentials)
    USE_MOCK_LLM = not (YANDEX_GPT_IAM_TOKEN and YANDEX_GPT_FOLDER_ID)

settings = Settings()