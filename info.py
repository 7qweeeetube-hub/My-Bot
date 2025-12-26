import os

# Database Config
# Enter multiple URLs separated by space
DATABASE_URIS = os.environ.get("DATABASE_URIS", "").split()
DATABASE_NAME = os.environ.get("DATABASE_NAME", "Cluster0")
COLLECTION_NAME = os.environ.get("COLLECTION_NAME", "Telegram_files")

# Telegram Config
API_ID = int(os.environ.get("API_ID", "12345"))
API_HASH = os.environ.get("API_HASH", "your_hash")
BOT_TOKEN = os.environ.get("BOT_TOKEN", "your_bot_token")
ADMINS = [int(i) for i in os.environ.get("ADMINS", "").split()]

# Monetization (Shortener) Config
SHORTENER_API = os.environ.get("SHORTENER_API", "") # Your API Key
SHORTENER_WEBSITE = os.environ.get("SHORTENER_WEBSITE", "") # e.g., 'bitly.com'
# How long (in seconds) the token is valid (e.g., 24 Hours = 86400)
TOKEN_TIMEOUT = int(os.environ.get("TOKEN_TIMEOUT", 86400))
