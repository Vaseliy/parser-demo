import random

import requests

from app.config import VK_ACCESS_TOKEN, VK_USER_ID
from app.vk_photo import upload_photo_to_message

VK_API_URL = "https://api.vk.com/method/messages.send"
VK_API_VERSION = "5.199"


def send_vk_message(
    message: str,
    user_id: int | None = None,
    access_token: str | None = None,
    attachment_path: str | None = None,
) -> dict:
    token = access_token or VK_ACCESS_TOKEN
    uid = user_id or VK_USER_ID

    if not token:
        raise RuntimeError("VK_ACCESS_TOKEN не задан в .env")
    if not uid:
        raise RuntimeError("VK_USER_ID не задан в .env")

    params = {
        "user_id": uid,
        "message": message,
        "random_id": random.randint(1, 2**31 - 1),
        "access_token": token,
        "v": VK_API_VERSION,
    }

    if attachment_path:
        attachment = upload_photo_to_message(attachment_path, uid)
        params["attachment"] = attachment

    r = requests.post(VK_API_URL, data=params, timeout=30)
    r.raise_for_status()
    data = r.json()
    if "error" in data:
        raise RuntimeError(f"VK error: {data['error']}")
    return data

if __name__ == "__main__":
    resp = send_vk_message("Привет из parser-demo!")
    print("Ответ ВК:", resp)
