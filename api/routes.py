from flask import Blueprint, request, jsonify
from services.summarization import SummarizationService
from utils.logger import logger

chat_bp = Blueprint('chat', __name__)
summarization_service = SummarizationService()

@chat_bp.route('/chat', methods=['POST'])
def chat():
    """Chat endpoint for text summarization"""
    try:
        # Get request data
        data = request.get_json()
        
        if not data:
            logger.warning("No JSON data provided")
            return jsonify({'error': 'Необходимо предоставить JSON данные'}), 400
        
        # Validate input
        message = data.get('message')
        
        if not message:
            logger.warning("Missing 'message' field")
            return jsonify({'error': 'Поле message обязательно'}), 400
        
        if not isinstance(message, str):
            logger.warning("Field 'message' is not a string")
            return jsonify({'error': 'Поле message должно быть строкой'}), 400
        
        if len(message.strip()) == 0:
            logger.warning("Field 'message' is empty")
            return jsonify({'error': 'Поле message не может быть пустым'}), 400
        
        if len(message) > 10000:
            logger.warning(f"Field 'message' too long: {len(message)} chars")
            return jsonify({'error': 'Поле message не должно превышать 10000 символов'}), 400
        
        # Process request
        logger.info("Processing chat request", 
            extra={'extra_data': {'message_length': len(message)}})
        
        result = summarization_service.summarize(message)
        
        return jsonify({
            'response': result['summary'],
            'from_cache': result['from_cache'],
            'processing_time': round(result['processing_time'], 3)
        }), 200
        
    except Exception as e:
        logger.error(f"Error processing request: {str(e)}", exc_info=True)
        return jsonify({'error': 'Внутренняя ошибка сервера'}), 500

@chat_bp.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({'status': 'ok'}), 200