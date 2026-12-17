class PromptBuilder:
    @staticmethod
    def build_summarization_prompt(text: str) -> dict:
        """Build prompt for text summarization"""
        system_prompt = (
            "Ты — полезный ассистент для суммаризации текста. "
            "Твоя задача — создать краткое, но информативное резюме предоставленного текста. "
            "Выделяй ключевые идеи и основные моменты. "
            "Ответ должен быть структурированным и понятным."
        )
        
        user_prompt = f"Суммаризируй следующий текст:\n\n{text}"
        
        return {
            'system_prompt': system_prompt,
            'user_prompt': user_prompt
        }