from flask import Flask
from api.routes import chat_bp
from config.settings import settings
from utils.logger import logger

def create_app():
    app = Flask(__name__)
    app.register_blueprint(chat_bp)
    return app

if __name__ == '__main__':
    logger.info("Starting LLM Service")
    logger.info(f"Mock mode: {settings.USE_MOCK_LLM}")
    
    app = create_app()
    app.run(
        host=settings.FLASK_HOST,
        port=settings.FLASK_PORT,
        debug=settings.FLASK_DEBUG
    )