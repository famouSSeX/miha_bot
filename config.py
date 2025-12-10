import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
ADMIN_ID = int(os.getenv("ADMIN_ID", "5606677454"))  # Замените на реальный ID админа
REPORT_CHAT_ID = int(os.getenv("REPORT_CHAT_ID", "-4993383393"))  # ID чата для отчётов