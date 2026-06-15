"""
Configuration module for the Ethiopian Political Posts Scraper
"""
import os
import json
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Config:
    """Configuration class for database and scraper settings"""
    
    # Database settings
    DB_HOST = os.getenv('DB_HOST', 'localhost')
    DB_PORT = int(os.getenv('DB_PORT', 3306))
    DB_NAME = os.getenv('DB_NAME', 'ethiopian_posts')
    DB_USER = os.getenv('DB_USER', 'root')
    DB_PASSWORD = os.getenv('DB_PASSWORD', '')
    
    # Scraper settings
    SCRAPER_MODE = os.getenv('SCRAPER_MODE', 'sample')

    # Facebook Graph API settings
    FACEBOOK_API_VERSION = os.getenv('FACEBOOK_API_VERSION', 'v20.0')
    FACEBOOK_ACCESS_TOKEN = os.getenv('FACEBOOK_ACCESS_TOKEN', '')
    FACEBOOK_PAGE_IDS = [
        page_id.strip()
        for page_id in os.getenv('FACEBOOK_PAGE_IDS', '').split(',')
        if page_id.strip()
    ]
    FACEBOOK_POST_LIMIT = int(os.getenv('FACEBOOK_POST_LIMIT', 25))
    FACEBOOK_PAGE_TOKENS_JSON = os.getenv('FACEBOOK_PAGE_TOKENS_JSON', '')
    
    @staticmethod
    def get_db_config():
        """Return database configuration as dictionary"""
        return {
            'host': Config.DB_HOST,
            'port': Config.DB_PORT,
            'database': Config.DB_NAME,
            'user': Config.DB_USER,
            'password': Config.DB_PASSWORD,
            'charset': 'utf8mb4'
        }

    @staticmethod
    def get_facebook_page_tokens():
        """
        Return optional per-page Facebook access tokens.

        FACEBOOK_PAGE_TOKENS_JSON can be a JSON object like:
        {"123456789": "page_token_for_123", "987654321": "page_token_for_987"}
        """
        if not Config.FACEBOOK_PAGE_TOKENS_JSON:
            return {}

        try:
            tokens = json.loads(Config.FACEBOOK_PAGE_TOKENS_JSON)
            if isinstance(tokens, dict):
                return {
                    str(page_id): str(token)
                    for page_id, token in tokens.items()
                    if page_id and token
                }
        except json.JSONDecodeError:
            pass

        return {}
