#🇳‌🇮‌🇰‌🇭‌🇮‌🇱‌
# Add your details here and then deploy by clicking on HEROKU Deploy button
import os
from os import environ

API_ID = int(environ.get("API_ID", "36038312"))
API_HASH = environ.get("API_HASH", "275b3591f656a88ba4c9f79621f54694)
BOT_TOKEN = environ.get("BOT_TOKEN", "8604964565:AAH313rFUhETIVlYbmBJAzLwM79041AB8OA")

OWNER = int(environ.get("OWNER", "8516302045"))
CREDIT = environ.get("CREDIT", "SK")
cookies_file_path = os.getenv("cookies_file_path", "youtube_cookies.txt")

TOTAL_USER = os.environ.get('TOTAL_USERS', '8516302045').split(',')
TOTAL_USERS = [int(user_id) for user_id in TOTAL_USER]

AUTH_USER = os.environ.get('AUTH_USERS', '8516302045').split(',')
AUTH_USERS = [int(user_id) for user_id in AUTH_USER]
if int(OWNER) not in AUTH_USERS:
    AUTH_USERS.append(int(OWNER))
