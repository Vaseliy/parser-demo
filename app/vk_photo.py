import requests

from app.config import VK_ACCESS_TOKEN

VK_API_VERSION = "5.199"


def _call(method: str, params: dict) -> dict:
    params = {**params, "access_token": VK_ACCESS_TOKEN, "v": VK_API_VERSION}
    r = requests.post(f"https://api.vk.com/method/{method}", data=params, timeout=30)
    r.raise_for_status()
    data = r.json()
    if "error" in data:
        raise RuntimeError(f"VK {method} error: {data['error']}")
    return data["response"]


def upload_photo_to_message(photo_path: str, peer_id: int) -> str:
    """Загружает фото и возвращает attachment-строку для messages.send."""
    # 1. Получаем сервер для загрузки
    server = _call("photos.getMessagesUploadServer", {"peer_id": peer_id})
    upload_url = server["upload_url"]

    # 2. Загружаем файл
    with open(photo_path, "rb") as f:
        upload_resp = requests.post(upload_url, files={"photo": f}, timeout=60)
    upload_resp.raise_for_status()
    uploaded = upload_resp.json()

    # 3. Сохраняем фото
    saved = _call(
        "photos.saveMessagesPhoto",
        {
            "photo": uploaded["photo"],
            "server": uploaded["server"],
            "hash": uploaded["hash"],
        },
    )
    photo = saved[0]
    return f"photo{photo['owner_id']}_{photo['id']}"
