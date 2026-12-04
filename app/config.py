import os

from dotenv import load_dotenv

load_dotenv()

VK_ACCESS_TOKEN = os.getenv("VK_ACCESS_TOKEN", "")
VK_USER_ID = int(os.getenv("VK_USER_ID", "0"))
RATE_CHANGE_THRESHOLD = float(os.getenv("RATE_CHANGE_THRESHOLD", "1.0"))
